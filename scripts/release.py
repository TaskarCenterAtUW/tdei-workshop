#!/usr/bin/env python3
"""Point everything at one GitHub org and one git ref (branch or release tag).

Updates, in one go:
  - tdei_helpers/config.yaml: github_org, colab_ref, and <GITHUB_ORG> in links
  - every notebook: the WORKSHOP_REPO and WORKSHOP_REF lines

Examples:
  python scripts/release.py --org my-org                       # first-time setup, keeps ref "main"
  python scripts/release.py --org my-org --ref workshop-2027-01 # freeze for the live workshop
Then commit, and for a release: git tag workshop-2027-01 && git push --tags
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--org", required=True, help="GitHub org or user that owns the repo")
    ap.add_argument("--repo", default="tdei-workshop")
    ap.add_argument("--ref", default="main", help="branch or tag the Colab links and installs use")
    a = ap.parse_args()

    cfg_path = ROOT / "tdei_helpers" / "config.yaml"
    cfg = cfg_path.read_text()
    cfg = re.sub(r"(?m)^github_org:.*$", f"github_org: {a.org}", cfg)
    cfg = re.sub(r"(?m)^repo:.*$", f"repo: {a.repo}", cfg)
    cfg = re.sub(r"(?m)^colab_ref:.*$", f"colab_ref: {a.ref}", cfg)
    cfg = cfg.replace("<GITHUB_ORG>", a.org)
    cfg_path.write_text(cfg)
    print(f"updated {cfg_path.relative_to(ROOT)}")

    for nb_path in sorted((ROOT / "notebooks").glob("*.ipynb")):
        nb = json.loads(nb_path.read_text())
        changed = False
        for cell in nb["cells"]:
            new = []
            for line in cell.get("source", []):
                line2 = re.sub(r'^WORKSHOP_REPO = ".*"', f'WORKSHOP_REPO = "{a.org}/{a.repo}"', line)
                line2 = re.sub(r'^WORKSHOP_REF = ".*"', f'WORKSHOP_REF = "{a.ref}"', line2)
                changed |= line2 != line
                new.append(line2)
            cell["source"] = new
        if changed:
            nb_path.write_text(json.dumps(nb, indent=1) + "\n")
            print(f"updated {nb_path.relative_to(ROOT)}")

    codeowners = ROOT / ".github" / "CODEOWNERS"
    print("\nRemember: edit .github/CODEOWNERS with real GitHub handles." if "<MAINTAINER_HANDLE>" in codeowners.read_text() else "")


if __name__ == "__main__":
    main()
