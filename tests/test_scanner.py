"""Tests for finding files in a folder.

Asking for a parameter named ``tmp_path`` makes pytest hand the test a fresh, 
empty directory that it deletes afterwards.

Run via "python -m pytest tests/test_scanner.py -q" in terminal.
Or via "python -m pytest tests/test_scanner.py -v" for more detail.
"""

import pytest

from media_search.scanner import find_files


def test_finds_files_in_nested_directories(tmp_path):
    (tmp_path / "photo.jpg").touch()
    (tmp_path / "notes.txt").touch()

    nested_directory = tmp_path / "vacation" / "day-one"
    nested_directory.mkdir(parents=True)
    (nested_directory / "clip.MOV").touch()

    expected_files = {
        tmp_path / "photo.jpg",
        tmp_path / "notes.txt",
        nested_directory / "clip.MOV",
    }

    # Compared as sets because the order os.walk returns files in is not
    # something we want to depend on.
    assert set(find_files(tmp_path)) == expected_files


def test_returns_nothing_for_an_empty_directory(tmp_path):
    assert find_files(tmp_path) == []


def test_ignores_directories_themselves(tmp_path):
    (tmp_path / "empty_folder").mkdir()

    assert find_files(tmp_path) == []


def test_accepts_a_string_path(tmp_path):
    (tmp_path / "photo.jpg").touch()

    assert find_files(str(tmp_path)) == [tmp_path / "photo.jpg"]


def test_missing_directory_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        find_files(tmp_path / "does-not-exist")


def test_file_instead_of_directory_raises_not_a_directory(tmp_path):
    some_file = tmp_path / "photo.jpg"
    some_file.touch()

    with pytest.raises(NotADirectoryError):
        find_files(some_file)
