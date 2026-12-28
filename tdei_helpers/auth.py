"""Get the TDEI username and password without ever putting them in a notebook."""
import os
from getpass import getpass


def _saved(name):
    """Read a value from Colab Secrets, or from an environment variable (local Jupyter)."""
    try:
        from google.colab import userdata  # only exists in Colab
        value = userdata.get(name)
    except Exception:  # not in Colab, no such secret, or Notebook access is off
        value = None
    return value or os.environ.get(name)


def load_login():
    """Return {"username": ..., "password": ...}, ready to send to TDEI. Nothing is printed.

    Uses TDEI_USERNAME and TDEI_PASSWORD from Colab Secrets. Asks for whichever is missing;
    the password is typed into a hidden box and isn't saved.
    """
    username, password = _saved("TDEI_USERNAME"), _saved("TDEI_PASSWORD")
    if not (username and password):
        print("TDEI_USERNAME or TDEI_PASSWORD isn't in Colab Secrets, or Notebook access is off. "
              "Type it here instead.")
    username = username or input("TDEI email: ")
    password = password or getpass("TDEI password (hidden): ")
    return {"username": username.strip(), "password": password}
