"""A small TDEI API client for the workshop notebooks.

Endpoint paths and the API-key header come from config.yaml. Values marked TODO there
must be confirmed against the TDEI Swagger docs before the workshop.
"""
import time

import requests

from .auth import load_api_key
from .config import environment, load_config


class TDEIError(RuntimeError):
    pass


class TDEIClient:
    def __init__(self, api_key, base_url, key_header="x-api-key", timeout=60):
        self._api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.key_header = key_header
        self.timeout = timeout

    def __repr__(self):  # never show the key
        return f"TDEIClient(base_url={self.base_url!r})"

    # ---- low-level ----
    def request(self, method, path, **kwargs):
        headers = {self.key_header: self._api_key, "Accept": "application/json"}
        headers.update(kwargs.pop("headers", {}))
        response = requests.request(
            method, self.base_url + path, headers=headers, timeout=self.timeout, **kwargs
        )
        if response.status_code in (401, 403):
            raise TDEIError(
                f"TDEI refused the request ({response.status_code}). Check that your key comes from the "
                f"same environment as {self.base_url} and that the secret has Notebook access."
            )
        if not response.ok:
            raise TDEIError(f"TDEI returned {response.status_code}: {response.text[:300]}")
        return response

    def get(self, path, **kwargs):
        return self.request("GET", path, **kwargs).json()

    def post(self, path, **kwargs):
        return self.request("POST", path, **kwargs).json()

    # ---- workshop helpers ----
    def list_datasets(self, **params):
        """Return a list of datasets (one page). Paging parameter names: TODO confirm in Swagger."""
        path = load_config()["api"]["datasets_path"]
        result = self.get(path, params=params or None)
        if isinstance(result, list):
            return result
        return next((v for v in result.values() if isinstance(v, list)), [])

    def wait_for_job(self, status_path, done=("COMPLETED", "FAILED"), every=5, limit=900, status_key="status"):
        """Poll a job until it finishes. TODO: set the real job-status path and field names.

        status_path: e.g. f"/jobs?job_id={job_id}" once confirmed.
        """
        start = time.time()
        while True:
            info = self.get(status_path)
            record = info[0] if isinstance(info, list) and info else info
            status = str(record.get(status_key, "")).upper()
            print(f"  job status: {status or 'unknown'} ({int(time.time() - start)}s)")
            if status in done:
                return record
            if time.time() - start > limit:
                raise TDEIError(f"Job still running after {limit}s. Check it in the TDEI Portal.")
            time.sleep(every)


def connect(env=None, secret_name="TDEI_API_KEY"):
    """Create a client for the configured environment using the key from Colab Secrets."""
    name, settings = environment(env)
    cfg = load_config()
    client = TDEIClient(load_api_key(secret_name), settings["api_base_url"], cfg["api"]["key_header"])
    print(f"Connected to TDEI {name}: {client.base_url}")
    return client
