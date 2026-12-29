"""A small TDEI API client for the workshop notebooks.

It signs in with a username and password, sends the access token with every call, and renews it
with the refresh token. The password is sent only to sign in and is never kept. API keys
aren't used: TDEI rejects uploads and quality reports that come with one.
"""
import time

import requests

from .auth import load_login
from .config import environment, load_config


class TDEIError(RuntimeError):
    pass


class TDEIClient:
    def __init__(self, base_url, timeout=60):
        self._token = None
        self._refresh_token = None
        self._token_ends = 0
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def __repr__(self):  # never show the tokens
        return f"TDEIClient(base_url={self.base_url!r})"

    # ---- signing in ----
    def sign_in(self):
        """Get new tokens with the username and password. The login isn't kept afterwards."""
        response = requests.post(self.base_url + "/authenticate", json=load_login(), timeout=self.timeout)
        if response.status_code in (400, 401, 404):  # 400: too short or simple to be a TDEI password
            raise TDEIError(
                f"TDEI could not sign you in ({response.status_code}). Check your username and password. "
                "They are the same as for the TDEI Portal. If you saved them in Colab Secrets, "
                "check TDEI_USERNAME and TDEI_PASSWORD there."
            )
        if not response.ok:
            raise TDEIError(
                f"TDEI could not sign you in ({response.status_code}). Check that you verified your email "
                f"address. TDEI said: {response.text[:300]}"
            )
        self._keep_tokens(response.json())

    def refresh(self):
        """Get new tokens with the refresh token. Returns False if TDEI no longer accepts it."""
        if not self._refresh_token:
            return False
        response = requests.post(
            self.base_url + "/refresh-token", json={"refreshToken": self._refresh_token}, timeout=self.timeout
        )
        if not response.ok:
            return False
        self._keep_tokens(response.json())
        return True

    def _keep_tokens(self, tokens):
        self._token = tokens["access_token"]
        self._refresh_token = tokens.get("refresh_token")
        # Renew up to a minute early, so a token doesn't run out just before a call
        lasts = tokens.get("expires_in", 300)
        self._token_ends = time.time() + lasts - min(60, lasts / 2)

    def auth_headers(self):
        """Return the header TDEI needs with every call. Renews the access token if it is about to expire."""
        if time.time() >= self._token_ends and not self.refresh():
            self.sign_in()
        return {"Authorization": f"Bearer {self._token}"}

    # ---- low-level ----
    def request(self, method, path, **kwargs):
        headers = {**self.auth_headers(), "Accept": "application/json"}
        headers.update(kwargs.pop("headers", {}))
        response = requests.request(
            method, self.base_url + path, headers=headers, timeout=self.timeout, **kwargs
        )
        if response.status_code == 401:
            raise TDEIError(
                "TDEI refused the request (401). Run the connect() cell again to sign in again."
            )
        if response.status_code == 403:
            raise TDEIError(
                "TDEI refused the request (403). Your account may not have the role this needs. "
                "Check your project group and role on the Dashboard of the TDEI Portal."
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

    def wait_for_job(self, status_path, done=("COMPLETED", "FAILED", "ABANDONED"), every=5, limit=900, status_key="status"):
        """Poll status_path until the job finishes, and return its record. See run_job."""
        start = time.time()
        while True:
            info = self.get(status_path)
            record = (info[0] if info else {}) if isinstance(info, list) else info
            status = str(record.get(status_key, "")).upper()
            print(f"  job status: {status or 'unknown'} ({int(time.time() - start)}s)")
            if status in done:
                return record
            if time.time() - start > limit:
                raise TDEIError(f"Job still running after {limit}s. Check it in the TDEI Portal.")
            time.sleep(every)

    def submit_job(self, path, **kwargs):
        """Start a TDEI job and return its job_id. TDEI replies with the ID as plain text."""
        response = self.request("POST", path, headers={"Accept": "*/*"}, **kwargs)
        job_id = response.text.strip().strip('"')
        print(f"Submitted job {job_id}")
        return job_id

    def run_job(self, job_id, project_group_id):
        """Wait for a job to finish and return its record. Raises TDEIError if it fails."""
        if not project_group_id:
            raise TDEIError("Set PROJECT_GROUP_ID first: copy the Project Id from your TDEI Portal Dashboard.")
        record = self.wait_for_job(f"/jobs?job_id={job_id}&tdei_project_group_id={project_group_id}")
        if str(record.get("status", "")).upper() != "COMPLETED":
            raise TDEIError(f"Job {job_id} did not complete: {record.get('message') or record}")
        return record

    def validate_osw(self, files, project_group_id):
        """Check OSW zip files with TDEI's validator. Raises TDEIError if any of them has a problem.

        files is a dict such as {"sidewalks": "sidewalks_osw.zip"}.
        """
        jobs = {}
        for kind, path in files.items():
            with open(path, "rb") as f:
                jobs[kind] = self.submit_job("/osw/validate", files={"dataset": f})
        problems = []
        for kind, job_id in jobs.items():
            try:
                self.run_job(job_id, project_group_id)
                print(f"{kind}: passed")
            except TDEIError as error:
                problems.append(f"{kind}: {error}")
        if problems:
            raise TDEIError("Don't use these files yet. " + " ".join(problems))

    def download_job(self, job_id, filename):
        """Save a finished job's output file and return its name."""
        response = self.request("GET", f"/job/download/{job_id}", headers={"Accept": "*/*"})
        with open(filename, "wb") as f:
            f.write(response.content)
        print(f"Saved {filename} ({len(response.content):,} bytes)")
        return filename


def connect(env=None):
    """Sign in to the configured environment with the login from Colab Secrets, and return a client."""
    name, settings = environment(env)
    client = TDEIClient(settings["api_base_url"])
    client.sign_in()
    print(f"Connected to TDEI {name}: {client.base_url}")
    return client
