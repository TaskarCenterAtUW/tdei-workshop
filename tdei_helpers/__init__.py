"""Shared helpers for the TDEI workshop notebooks.

Typical use in a notebook:

    from tdei_helpers import connect, milestone
    tdei = connect()                 # signs in with the login from Colab Secrets
    datasets = tdei.list_datasets()
    milestone("You found your first datasets!")
"""
from .auth import load_login
from .client import TDEIClient, TDEIError, connect
from .config import api_url, load_config
from .files import check_files, save_to_computer
from .osw import label_pieces, read_osw
from .ui import milestone

__all__ = ["connect", "TDEIClient", "TDEIError", "load_login", "api_url", "load_config", "milestone",
           "check_files", "save_to_computer", "label_pieces", "read_osw"]
__version__ = "0.5.0"
