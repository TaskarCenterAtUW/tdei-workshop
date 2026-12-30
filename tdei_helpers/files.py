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


def close_session():
    """Close this notebook's Colab session, so the next notebook can start. Asks first: it deletes the files."""
    try:
        from google.colab import runtime
    except ImportError:
        print("You aren't using Colab, so there is no session to close.")
        return
    print("This closes the session and deletes the files in it. The copies on your computer stay.")
    answer = input("Are the files you need in your Downloads folder? Type yes to close: ")
    if answer.strip().lower() not in ("yes", "y"):
        print("Nothing was closed. Run this cell again when you're ready.")
        return
    print("Closing. You can now open the next notebook.")
    runtime.unassign()
