"""Find the files a notebook needs, and save results for the next notebook."""
import shutil
import time
from pathlib import Path

DRIVE = Path("/content/drive")       # where Colab shows Google Drive
DRIVE_FOLDER = "TDEI Workshop"       # the folder in My Drive that the notebooks share


def _drive_folder():
    """Connect Google Drive and return the workshop folder, or None if that isn't possible."""
    try:
        from google.colab import drive
    except ImportError:
        return None  # not in Colab: files stay on this computer
    if not (DRIVE / "MyDrive").is_dir():
        print("Colab asks to connect Google Drive, so your notebooks can share files.")
        try:
            drive.mount(str(DRIVE))
        except Exception:  # Colab raises different errors for "No thanks", a timeout or a blocked account
            print("Google Drive isn't connected. Use the copies in your Downloads folder instead.")
            return None
    folder = DRIVE / "MyDrive" / DRIVE_FOLDER
    folder.mkdir(exist_ok=True)
    return folder


def check_files(*names):
    """Find these files in the notebook or in the Google Drive folder. Stop with instructions if one is missing."""
    missing = [name for name in names if not Path(name).is_file()]
    from_drive = {}
    folder = _drive_folder() if missing else None
    if folder:
        for name in missing:
            saved = folder / Path(name).name
            if saved.is_file():
                shutil.copy2(saved, name)
                from_drive[name] = time.strftime("%d %b %Y %H:%M UTC", time.gmtime(saved.stat().st_mtime))
        missing = [name for name in missing if name not in from_drive]
    for name in names:
        if name not in missing:
            where = f", from Google Drive, saved {from_drive[name]}" if name in from_drive else ""
            print(f"Found {name} ({Path(name).stat().st_size:,} bytes{where})")
    if missing:
        raise FileNotFoundError(
            f"Not found: {', '.join(missing)}. Select the folder icon on the left, upload the file, "
            "and wait until its name appears in the list. Check that the name in this cell matches it "
            "exactly, then run this cell again."
        )


def save_to_drive(*names):
    """Copy files to the workshop folder in Google Drive, where the next notebook finds them."""
    folder = _drive_folder()
    if folder is None:
        return
    try:
        for name in names:
            shutil.copyfile(name, folder / Path(name).name)
    except OSError as error:  # for example, Drive is full
        print(f"Couldn't save to Google Drive ({error}). Use the copies in your Downloads folder instead.")
        return
    print(f"Saved to Google Drive, in the folder {DRIVE_FOLDER}: {', '.join(Path(n).name for n in names)}")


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
        from google.colab import drive, runtime
    except ImportError:
        print("You aren't using Colab, so there is no session to close.")
        return
    print("This closes the session and deletes the files in it. Copies in Google Drive and on your computer stay.")
    answer = input("Are the files you need in Google Drive or your Downloads folder? Type yes to close: ")
    if answer.strip().lower() not in ("yes", "y"):
        print("Nothing was closed. Run this cell again when you're ready.")
        return
    if (DRIVE / "MyDrive").is_dir():
        print("Finishing the copy to Google Drive...")
        try:
            drive.flush_and_unmount(timeout_ms=120000)
        except Exception:
            print("Google Drive didn't finish saving, so nothing was closed. Check that your files are in "
                  "your Downloads folder. Then select Runtime > Disconnect and delete runtime.")
            return
    print("Closing. You can now open the next notebook.")
    runtime.unassign()
