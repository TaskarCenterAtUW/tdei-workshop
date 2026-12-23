"""Shared helpers for the TDEI workshop notebooks.

Typical use in a notebook:

    from tdei_helpers import connect, milestone
    tdei = connect()                 # reads TDEI_API_KEY from Colab Secrets
    datasets = tdei.list_datasets()
    milestone("You found your first datasets!")
"""
from .auth import load_api_key
from .client import TDEIClient, TDEIError, connect
from .config import load_config
from .ui import milestone

__all__ = ["connect", "TDEIClient", "TDEIError", "load_api_key", "load_config", "milestone"]
__version__ = "0.2.0"
