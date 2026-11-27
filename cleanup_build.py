"""
Remove the folders and files created by build_app.py.

Usage:
    python cleanup_build.py
"""

from pathlib import Path
import shutil


HERE = Path(__file__).resolve().parent


def main():
    folders = (
        HERE / "dist",
        HERE / "build",
        HERE / "__pycache__",
    )
    files = (
        HERE / "Bill Calendar.spec",
    )

    for folder in folders:
        if folder.is_dir():
            shutil.rmtree(folder)
            print(f"Removed folder: {folder}")

    for file in files:
        if file.is_file():
            file.unlink()
            print(f"Removed file: {file}")


if __name__ == "__main__":
    main()
