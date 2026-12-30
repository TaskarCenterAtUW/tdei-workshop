"""Shared helpers for the TDEI workshop notebooks.

Typical use in a notebook:

    from tdei_client import CommonAPIsApi
    from tdei_helpers import connect, milestone
    tdei = connect()                 # signs in with the login from Colab Secrets
    datasets = CommonAPIsApi(tdei).list_dataset_files()
    milestone("You found your first datasets!")
"""
from .auth import load_login
from .config import load_config
from .files import check_files, close_session, save_to_computer, save_to_drive
from .osw import label_pieces, read_osw
from .session import TDEIError, connect, save_job_result, wait_for_job
from .ui import milestone

__all__ = ["connect", "wait_for_job", "save_job_result", "TDEIError", "load_login", "load_config", "milestone",
           "check_files", "save_to_computer", "save_to_drive", "close_session", "label_pieces", "read_osw"]
__version__ = "0.8.0"
