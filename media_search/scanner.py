"""Finds files inside a folder."""

import os
from pathlib import Path


def find_files(directory_path: Path | str) -> list[Path]:
    """Return every file inside directory_path, including nested folders."""
    directory_path = Path(directory_path)

    if not directory_path.exists():
        raise FileNotFoundError(f"Directory does not exist: {directory_path}")
    if not directory_path.is_dir():
        raise NotADirectoryError(f"Path is not a directory: {directory_path}")

    found_files = []

    # os.walk visits every folder underneath directory_path, one at a time,
    # and gives us the names of the files it contains.
    for current_folder, subfolder_names, file_names in os.walk(directory_path):
        for file_name in file_names:
            found_files.append(Path(current_folder) / file_name)

    return found_files
