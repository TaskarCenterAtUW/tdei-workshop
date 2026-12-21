"""Load the TDEI API key without ever putting it in a notebook."""
import os


def load_api_key(name="TDEI_API_KEY"):
    """Read the key from Colab Secrets, or from an environment variable (CI, local Jupyter).

    The key is returned, never printed.
    """
    key = None
    try:
        from google.colab import userdata  # only exists in Colab
        try:
            key = userdata.get(name)
        except Exception:
            key = None
    except ImportError:
        pass
    key = key or os.environ.get(name)
    if not key:
        raise RuntimeError(
            f"{name} not found. In Colab, open the key icon in the left sidebar, add a secret "
            f"named {name}, and turn on Notebook access. Outside Colab, set the {name} environment variable."
        )
    return key.strip()
