#!/usr/bin/env python3
"""Build the codelab site.

For every codelabs/<module>/<file>.md (folders starting with "_" are skipped):
  1. replace {{KEY}} tokens with values from tdei_helpers/config.yaml
  2. run `claat export` to turn it into HTML
  3. add the TDEI theme stylesheet to the page, and point its close and Done buttons at the
     landing page
Then copy the theme folder and write a landing page listing all modules.

Usage:  python scripts/build.py [--out build] [--claat claat]
"""
import argparse
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def load_tokens():
    cfg = yaml.safe_load((ROOT / "tdei_helpers" / "config.yaml").read_text())
    env = cfg["environments"][cfg["tdei_env"]]
    colab_base = (
        f"https://colab.research.google.com/github/"
        f"{cfg['github_org']}/{cfg['repo']}/blob/{cfg['colab_ref']}"
    )
    tokens = {
        "PORTAL_URL": env["portal_url"],
        "API_BASE_URL": env["api_base_url"],
        "WIKI_URL": cfg["links"]["wiki_url"],
        "USER_API_DOCS_URL": cfg["links"]["user_api_docs_url"],
        "DATA_API_DOCS_URL": cfg["links"]["data_api_docs_url"],
        "COLAB_BASE": colab_base,
        "GITHUB_ORG": cfg["github_org"],
        "REPO": cfg["repo"],
        "TDEI_ENV": cfg["tdei_env"],
    }
    return cfg, tokens


def fill(text, tokens, source):
    def sub(m):
        key = m.group(1)
        if key not in tokens:
            sys.exit(f"{source}: unknown token {{{{{key}}}}}")
        return str(tokens[key])
    # Tokens are uppercase; lowercase ones such as Overpass Turbo's {{bbox}} are page content
    return re.sub(r"\{\{([A-Z][A-Z0-9_]*)\}\}", sub, text)


def read_meta(md_text):
    """Read the claat metadata header (key: value lines before the first # title)."""
    meta, title = {}, ""
    for line in md_text.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
            break
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip().lower()] = v.strip()
    return meta, title


def inject_theme(index_html: Path):
    page = index_html.read_text()
    link = '<link rel="stylesheet" href="../theme/tdei-theme.css">'
    if link not in page:
        page = page.replace("</head>", f"  {link}\n</head>", 1)
        index_html.write_text(page)


# The codelab library links its close and Done buttons to "/", the root of the domain. The site
# is published in a subfolder (/tdei-workshop/), so send them to the landing page instead.
HOME_LINK_SCRIPT = """<script>
    (function () {
      function fix() {
        document.querySelectorAll('#arrow-back, #done').forEach(function (a) {
          if (a.getAttribute('href') !== '../') a.setAttribute('href', '../');
        });
      }
      fix();
      new MutationObserver(fix).observe(document.body, {childList: true, subtree: true});
    })();
  </script>"""


def inject_home_link(index_html: Path):
    page = index_html.read_text()
    if "</body>" not in page:
        sys.exit(f"{index_html}: no </body> tag, so the close button can't be fixed")
    head, tail = page.rsplit("</body>", 1)
    index_html.write_text(f"{head}  {HOME_LINK_SCRIPT}\n</body>{tail}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="build")
    ap.add_argument("--claat", default="claat")
    args = ap.parse_args()

    cfg, tokens = load_tokens()
    out = (ROOT / args.out).resolve()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    sources = sorted(
        p for p in (ROOT / "codelabs").glob("*/*.md") if not p.parent.name.startswith("_")
    )
    if not sources:
        sys.exit("No codelabs found.")

    modules = []
    with tempfile.TemporaryDirectory() as tmp:
        for src in sources:
            text = fill(src.read_text(), tokens, src)
            meta, title = read_meta(text)
            cid = meta.get("id")
            if not cid:
                sys.exit(f"{src}: missing 'id:' in the metadata header")
            filled = Path(tmp) / src.name
            filled.write_text(text)
            # claat resolves image paths relative to the Markdown file it reads
            images = Path(tmp) / "img"
            shutil.rmtree(images, ignore_errors=True)
            if (src.parent / "img").is_dir():
                shutil.copytree(src.parent / "img", images)
            subprocess.run([args.claat, "export", "-o", str(out), str(filled)], check=True)
            index = out / cid / "index.html"
            if not index.exists():
                sys.exit(f"claat did not produce {index}")
            inject_theme(index)
            inject_home_link(index)
            modules.append({"id": cid, "title": title, "summary": meta.get("summary", "")})
            print(f"built {cid}")

    shutil.copytree(ROOT / "theme", out / "theme")
    if not (ROOT / "theme" / "tdei-logo.png").exists():
        print("WARNING: theme/tdei-logo.png is missing; the landing page header will show alt text. "
              "See theme/README.md.")

    template = (ROOT / "site" / "index.template.html").read_text()
    cards = "\n".join(
        f'      <li class="module"><a href="{html.escape(m["id"])}/">'
        f'<span class="module-title">{html.escape(m["title"])}</span>'
        f'<span class="module-summary">{html.escape(m["summary"])}</span></a></li>'
        for m in modules
    )
    page = (
        template.replace("{{SITE_TITLE}}", html.escape(cfg["site"]["title"]))
        .replace("{{SITE_TAGLINE}}", html.escape(cfg["site"]["tagline"]))
        .replace("{{MODULES}}", cards)
    )
    (out / "index.html").write_text(page)
    verify = (ROOT / "site" / "verify.template.html").read_text()
    (out / "verify.html").write_text(verify.replace("{{SITE_TITLE}}", html.escape(cfg["site"]["title"])))
    shutil.copy(ROOT / "certificates" / "issued.json", out / "certificates.json")
    (out / ".nojekyll").write_text("")
    print(f"site written to {out}")


if __name__ == "__main__":
    main()
