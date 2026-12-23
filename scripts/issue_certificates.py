#!/usr/bin/env python3
"""Create a PDF certificate for each person who finished the workshop.

Usage:
  python scripts/issue_certificates.py certificates/private/names.csv

The CSV needs the columns "name" and "date" (YYYY-MM-DD, the day they finished).
Copy certificates/names.example.csv to start.

Private, never committed (certificates/private/):
  - one PDF per person
  - issued.csv: who has which certificate
Public, commit it (certificates/issued.json):
  - hashes and dates that let the verify page check a certificate. It holds no names or IDs.

People already in issued.csv with the same name and date are skipped, so it is safe to run again.
"""
import argparse
import csv
import hashlib
import html
import json
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CERTS = ROOT / "certificates"
PRIVATE = CERTS / "private"
PUBLIC_RECORD = CERTS / "issued.json"
PRIVATE_LOG = PRIVATE / "issued.csv"
LOG_FIELDS = ["name", "date", "certificate_id", "file"]
ALPHABET = "23456789ABCDEFGHJKMNPQRSTVWXYZ"  # no 0/O, 1/I/L or U, which are easy to misread
CHROME_PATHS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome", "chromium", "chromium-browser", "chrome",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]


def new_id():
    code = "".join(secrets.choice(ALPHABET) for _ in range(16))
    return "TDEI-" + "-".join(code[i:i + 4] for i in range(0, 16, 4))


# site/verify.template.html must build these two hashes in exactly the same way.
def normalize_name(name):
    return " ".join(unicodedata.normalize("NFKC", name).lower().split())


def public_record(cert_id, name, day):
    def digest(text):
        return hashlib.sha256(text.encode("utf-8")).hexdigest()
    return {"id_hash": digest(f"id:{cert_id}"),
            "name_hash": digest(f"name:{cert_id}:{normalize_name(name)}"),
            "date": day}


def read_people(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows or not {"name", "date"} <= set(rows[0]):
        sys.exit(f"{path}: needs a header row with the columns name and date, and at least one person.")
    people, problems = [], []
    for line, row in enumerate(rows, 2):
        name, day = " ".join((row["name"] or "").split()), (row["date"] or "").strip()
        if not name and not day:
            continue
        if not name or len(name) > 60:
            problems.append(f"line {line}: the name is missing or longer than 60 characters")
        try:
            if date.fromisoformat(day).isoformat() != day:
                raise ValueError
        except ValueError:
            problems.append(f"line {line}: date {day!r} should look like 2027-01-15")
        people.append((name, day))
    if problems:
        sys.exit(f"{path}: nothing was issued.\n  " + "\n  ".join(problems))
    return people


def find_chrome(given):
    for candidate in [given] if given else CHROME_PATHS:
        found = shutil.which(candidate) or (candidate if Path(candidate).is_file() else None)
        if found:
            return found
    sys.exit("Google Chrome was not found. Pass its location with --chrome.")


def print_pdf(chrome, page, pdf, profile, limit=60):
    """Print an HTML file to PDF. Chrome can stay open after printing, so wait for the file instead."""
    process = subprocess.Popen(
        [chrome, "--headless", "--disable-gpu", "--no-first-run", f"--user-data-dir={profile}",
         "--no-pdf-header-footer", "--virtual-time-budget=5000", f"--print-to-pdf={pdf}", page.as_uri()],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        end = time.time() + limit
        while time.time() < end:
            exited = process.poll() is not None
            if pdf.exists() and b"%%EOF" in pdf.read_bytes()[-32:]:
                return
            if exited:
                break
            time.sleep(0.2)
        raise RuntimeError(f"Chrome did not create {pdf.name}")
    finally:
        if process.poll() is None:
            process.terminate()
            process.wait(timeout=10)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv", help="CSV file with the columns name and date")
    ap.add_argument("--chrome", help="location of Google Chrome, if it is not found automatically")
    args = ap.parse_args()

    cfg = yaml.safe_load((ROOT / "tdei_helpers" / "config.yaml").read_text())
    verify_page = cfg["site"]["url"].rstrip("/") + "/verify.html"
    template = (CERTS / "certificate.template.html").read_text(encoding="utf-8")
    chrome = find_chrome(args.chrome)

    log = []
    if PRIVATE_LOG.exists():
        with open(PRIVATE_LOG, newline="", encoding="utf-8") as f:
            log = list(csv.DictReader(f))
    done = {(normalize_name(r["name"]), r["date"]) for r in log}
    todo = []
    for name, day in read_people(args.csv):
        key = (normalize_name(name), day)
        if key in done:
            print(f"skipped {name}: already issued for {day}")
            continue
        done.add(key)
        todo.append((name, day, new_id()))
    if not todo:
        print("No new certificates to issue.")
        return

    PRIVATE.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        tmp = Path(tmp)
        shutil.copytree(ROOT / "theme", tmp / "theme")

        def make(item):
            number, (name, day, cert_id) = item
            d = date.fromisoformat(day)
            values = {
                "NAME": html.escape(name),
                "NAME_CLASS": "long" if len(name) > 28 else "",
                "DATE": f"{d:%B} {d.day}, {d.year}",
                "SITE_TITLE": html.escape(cfg["site"]["title"]),
                "CERT_ID": cert_id,
                # after "#", so the ID is not sent to the web server
                "VERIFY_URL": f"{verify_page}#{cert_id}",
                "VERIFY_LABEL": verify_page.split("://")[1],
            }
            page = tmp / f"{number}.html"
            page.write_text(re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], template), encoding="utf-8")
            safe_name = re.sub(r"[^\w-]+", "-", name).strip("-") or "certificate"
            pdf = PRIVATE / f"{safe_name}-{cert_id}.pdf"
            print_pdf(chrome, page, pdf, tmp / f"chrome-{number}")
            return {"name": name, "date": day, "certificate_id": cert_id, "file": pdf.name}

        with ThreadPoolExecutor(max_workers=3) as pool:
            issued = list(pool.map(make, enumerate(todo)))

    # Record only after every PDF exists, so a failed run leaves nothing half-issued
    with open(PRIVATE_LOG, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, LOG_FIELDS)
        writer.writeheader()
        writer.writerows(log + issued)
    records = json.loads(PUBLIC_RECORD.read_text()) if PUBLIC_RECORD.exists() else []
    records += [public_record(r["certificate_id"], r["name"], r["date"]) for r in issued]
    # Sorted by hash, so the order does not hint at who is who
    records.sort(key=lambda r: r["id_hash"])
    PUBLIC_RECORD.write_text(json.dumps(records, indent=1) + "\n")

    print(f"Issued {len(issued)} certificates in {PRIVATE.relative_to(ROOT)}/")
    print("Next: run scripts/build.py, then commit and push certificates/issued.json and build/.")
    print("Send the PDFs after the site is updated, or the verify page won't recognize them.")


if __name__ == "__main__":
    main()
