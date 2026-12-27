import re
from pathlib import Path

import pytest

from intuition.cli.utils.file_management import (
    create_directory,
    create_file,
)


def _test_create_directory_core(
    target_path: Path,
    allow_relative: bool = False,
    *,
    message: str = "",
) -> None:
    if message:
        with pytest.raises(ValueError, match=f"^{re.escape(message)}$") as exc_info:
            create_directory(target_path, allow_relative=allow_relative)
        assert str(exc_info.value) == message
    else:
        result = create_directory(target_path, allow_relative=allow_relative)

        assert result.exists()
        assert result.is_dir()
        assert result == target_path


def _test_create_file_core(
    target_path: Path,
    allow_relative: bool = False,
    *,
    message: str = "",
) -> None:
    if message:
        with pytest.raises(ValueError, match=f"^{re.escape(message)}$") as exc_info:
            create_file(target_path, allow_relative=allow_relative)
        assert str(exc_info.value) == message
    else:
        result = create_file(target_path, allow_relative=allow_relative)
        assert result.exists()
        assert result.is_file()
        assert result == target_path


def test_create_directory_absolute(tmp_path: Path) -> None:
    # 絶対パスでのテスト
    target_path = tmp_path / "test_dir"
    _test_create_directory_core(target_path)


def test_create_directory_relative(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # 相対パスでのテスト
    monkeypatch.chdir(tmp_path)
    target_path = Path("test_dir")
    _test_create_directory_core(target_path, allow_relative=True)


def test_create_directory_existing_file(tmp_path: Path) -> None:
    # 既存のファイルがある場合のテスト
    existing_file = tmp_path / "existing_file.txt"
    existing_file.touch()

    _test_create_directory_core(
        existing_file,
        message=f"Path {existing_file} is not a directory.",
    )


def test_create_file_absolute(tmp_path: Path) -> None:
    # 絶対パスでのテスト
    target_path = tmp_path / "test_file.txt"
    _test_create_file_core(target_path)


def test_create_file_relative(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # 相対パスでのテスト
    monkeypatch.chdir(tmp_path)
    target_path = Path("test_file.txt")
    _test_create_file_core(target_path, allow_relative=True)


def test_create_file_existing_directory(tmp_path: Path) -> None:
    # 既存のディレクトリがある場合のテスト
    existing_dir = tmp_path / "existing_dir"
    existing_dir.mkdir()

    _test_create_file_core(existing_dir, message=f"Path {existing_dir} is not a file.")
