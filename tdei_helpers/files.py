"""Find the files people add to a notebook, and save results to their computer."""
from pathlib import Path


def check_files(*names):
    """Stop with instructions if any of these files isn't in the notebook's Files panel yet."""
    missing = [name for name in names if not Path(name).is_file()]
    for name in names:
        if name not in missing:
            print(f"Found {name} ({Path(name).stat().st_size:,} bytes)")
    if missing:
        raise FileNotFoundError(
            f"Not found: {', '.join(missing)}. Select the folder icon on the left, upload the file, "
            "and wait until its name appears in the list. Check that the name in this cell matches it "
            "exactly, then run this cell again."
        )


def save_to_computer(*names):
    """Download files from Colab to your computer. Outside Colab they are already on it."""
    try:
        from google.colab import files
    except ImportError:
        return
    for name in names:
        files.download(name)
