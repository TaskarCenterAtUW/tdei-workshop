"""Sign in to TDEI and run its jobs, using the generated library in tdei_client/.

connect() signs in with a username and password, and returns a connection that the library's classes
use, for example OSWApi(tdei). The access token is renewed when it is about to run out. The password is
sent only to sign in and is never kept.
"""
import time

from tdei_client import ApiClient, AuthenticationApi, CommonAPIsApi, Configuration, LoginModel, RefreshTokenRequest
from tdei_client.exceptions import ApiException

from .auth import load_login
from .config import environment


class TDEIError(RuntimeError):
    pass


HELP = {
    401: "You aren't signed in, or your sign-in ran out. Run the connect() cell again.",
    403: "Your account may not have the role this needs. Check your project group and role on the "
         "Dashboard of the TDEI Portal.",
}


class _Login(Configuration):
    """The library's settings, with an access token that renews itself."""

    def __init__(self, host):
        self._token = None
        self._refresh_token = None
        self._token_ends = 0
        super().__init__(host=host)
        self._auth = AuthenticationApi(ApiClient(Configuration(host=host)))

    @property
    def access_token(self):  # the library reads this for every call
        if time.time() >= self._token_ends and not self._refresh():
            self.sign_in()
        return self._token

    @access_token.setter
    def access_token(self, value):  # the library sets it to None once, when it starts
        self._token = value

    def sign_in(self):
        """Get new tokens with the username and password. The login isn't kept afterwards."""
        try:
            self._keep(self._auth.authenticate(LoginModel(**load_login()), _request_timeout=60))
        except ApiException as error:
            if error.status in (400, 401, 404):  # 400: too short or simple to be a TDEI password
                raise TDEIError(
                    f"TDEI could not sign you in ({error.status}). Check your username and password. "
                    "They are the same as for the TDEI Portal. If you saved them in Colab Secrets, "
                    "check TDEI_USERNAME and TDEI_PASSWORD there."
                ) from None
            raise TDEIError(
                f"TDEI could not sign you in ({error.status}). Check that you verified your email "
                f"address. TDEI said: {(error.body or '')[:300]}"
            ) from None

    def _refresh(self):
        """Get new tokens with the refresh token. Returns False if TDEI no longer accepts it."""
        if not self._refresh_token:
            return False
        try:
            request = RefreshTokenRequest.from_dict({"refreshToken": self._refresh_token})
            self._keep(self._auth.refresh_token(request, _request_timeout=60))
        except ApiException:
            return False
        return True

    def _keep(self, tokens):
        self._token = tokens.access_token
        self._refresh_token = tokens.refresh_token
        # Renew up to a minute early, so a token doesn't run out just before a call
        lasts = tokens.expires_in or 300
        self._token_ends = time.time() + lasts - min(60, lasts / 2)


class TDEIConnection(ApiClient):
    """The library's connection to TDEI. It prints each request, and explains errors in plain words."""

    show_requests = True

    def __repr__(self):  # never show the tokens
        return f"TDEIConnection({self.configuration.host!r})"

    def call_api(self, method, url, *args, **kwargs):
        response = super().call_api(method, url, *args, **kwargs)
        if self.show_requests:
            print(f"{method} {url} -> {response.status}")
        return response

    def response_deserialize(self, response_data, response_types_map=None):
        try:
            return super().response_deserialize(response_data, response_types_map)
        except ApiException as error:
            said = (response_data.data or b"").decode("utf-8", "replace")[:300]
            raise TDEIError(f"TDEI returned {error.status}. {HELP.get(error.status, '')} TDEI said: {said}") from None


def connect(env=None):
    """Sign in with the login from Colab Secrets, and return a connection for the library to use."""
    name, settings = environment(env)
    login = _Login(settings["api_base_url"])
    login.sign_in()
    print(f"Connected to TDEI {name}: {login.host}")
    return TDEIConnection(login)


def wait_for_job(tdei, job_id, project_group_id, every=5, limit=900):
    """Check on a job until it finishes, and return its details. Raises TDEIError if it fails."""
    if not project_group_id:
        raise TDEIError("Set PROJECT_GROUP_ID first: copy the Project Id from your TDEI Portal Dashboard.")
    common = CommonAPIsApi(tdei)
    start = time.time()
    tdei.show_requests = False  # the same request many times would fill the screen
    try:
        while True:
            jobs = common.list_jobs(project_group_id, job_id=str(job_id), _request_timeout=60)
            job = jobs[0] if jobs else None
            status = job.status if job else "not listed yet"
            print(f"  job {job_id}: {status} ({int(time.time() - start)}s)")
            if status == "COMPLETED":
                return job
            if status in ("FAILED", "ABANDONED"):
                raise TDEIError(f"Job {job_id} did not complete: {job.message or status}")
            if time.time() - start > limit:
                raise TDEIError(f"Job {job_id} is still running after {limit} seconds. Check it in the TDEI Portal.")
            time.sleep(every)
    finally:
        tdei.show_requests = True


def save_job_result(tdei, job_id, filename):
    """Download a finished job's output file, save it, and return its name."""
    content = CommonAPIsApi(tdei).job_download(str(job_id), _request_timeout=300)
    with open(filename, "wb") as f:
        f.write(content)
    print(f"Saved {filename} ({len(content):,} bytes)")
    return filename
