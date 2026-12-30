#!/usr/bin/env python3
"""Create the tdei_client/ folder: a Python library for the TDEI API, generated from TDEI's Swagger file.

Run this again when the TDEI API changes. Never edit tdei_client/ by hand: the next run replaces it.

    python scripts/generate_client.py

It needs uv (https://docs.astral.sh/uv/), which downloads the generator, OpenAPI Generator.
"""
import json
import shutil
import subprocess
import tempfile
import urllib.request
from pathlib import Path

SPEC_URL = "https://raw.githubusercontent.com/TaskarCenterAtUW/TDEI-ExternalAPIs/main/tdei-api-gateway-prod.json"
GENERATOR = "openapi-generator-cli[jdk4py]==7.29.0"
ROOT = Path(__file__).resolve().parent.parent

# The library refuses a reply that doesn't match the Swagger file exactly. TDEI sometimes sends more than
# the file lists, such as the job type "Quality-Report", so any value is accepted in these replies.
LOOSE_REPLIES = ["JobDetails", "DatasetItem"]


def prepare(spec):
    """Adjust a copy of the Swagger file so the generated library works with TDEI's real replies."""
    schemas = spec["components"]["schemas"]
    for name in LOOSE_REPLIES:
        schemas[name].pop("required", None)
        for field, details in schemas[name]["properties"].items():
            schemas[name]["properties"][field] = {"description": details.get("description", field), "nullable": True}

    # Send only the union settings people choose, not every default
    for name, schema in schemas.items():
        if name.startswith("Union"):
            for details in schema.get("properties", {}).values():
                details.pop("default", None)

    # Say that a downloaded job result is a file; without this the library throws the file away
    reply = spec["paths"]["/api/v1/job/download/{job_id}"]["get"]["responses"]["200"]
    reply["content"] = {"application/octet-stream": {"schema": {"type": "string", "format": "binary"}}}
    return spec


def main():
    with urllib.request.urlopen(SPEC_URL, timeout=60) as response:
        spec = prepare(json.load(response))
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        (folder / "spec.json").write_text(json.dumps(spec))
        subprocess.run(
            ["uvx", "--from", GENERATOR, "openapi-generator-cli", "generate", "-g", "python",
             "-i", str(folder / "spec.json"), "-o", str(folder / "out"),
             "--additional-properties=packageName=tdei_client"],
            check=True, stdout=subprocess.DEVNULL,
        )
        target = ROOT / "tdei_client"
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(folder / "out" / "tdei_client", target)
    print(f"Created tdei_client/ with {len(list(target.rglob('*.py')))} files.")


if __name__ == "__main__":
    main()
