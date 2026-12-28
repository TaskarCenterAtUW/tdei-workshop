"""Read config.yaml, which ships inside this package (one copy for the site build and the notebooks)."""
from functools import lru_cache
from importlib import resources

import yaml


@lru_cache(maxsize=1)
def load_config():
    text = resources.files("tdei_helpers").joinpath("config.yaml").read_text()
    return yaml.safe_load(text)


def environment(name=None):
    """Return (name, settings) for a TDEI environment; defaults to tdei_env in config.yaml."""
    cfg = load_config()
    name = name or cfg["tdei_env"]
    if name not in cfg["environments"]:
        raise ValueError(f"Unknown TDEI environment '{name}'. Choose from: {', '.join(cfg['environments'])}")
    return name, cfg["environments"][name]


def api_url(env=None):
    """Return the base address of the TDEI API, for example to use with requests."""
    return environment(env)[1]["api_base_url"].rstrip("/")
