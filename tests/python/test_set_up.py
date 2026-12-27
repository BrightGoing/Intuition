import json
from typing import TYPE_CHECKING

import pytest
from rich.console import Console

from intuition.cli.cli import PROJECT_ROOT
from intuition.cli.commands.setup import setup
from intuition.cli.utils.file_management import create_files_from_dict

if TYPE_CHECKING:
    from pathlib import Path


@pytest.fixture
def workspace(tmp_path: Path) -> Path:
    settings = tmp_path / "settings.json"

    try:
        s = (PROJECT_ROOT / "settings.json").read_text(encoding="utf-8")
        data = json.loads(s)

        settings.write_text(json.dumps(data), encoding="utf-8")
    except Exception as e:
        err_console = Console(stderr=True)
        err_console.print(f"[red]Error reading settings.json: {e}[/red]")
        raise

    return tmp_path


def test_setup(workspace: Path) -> None:
    space = workspace / "space"

    # ファイルを正しく作れているのかのテスト
    for i in range(10):
        path = setup(project_root=workspace)

        assert path.exists()
        assert path.is_file()
        assert path.name == f"{i}.json"

    gitignore = space / ".gitignore"

    assert gitignore.exists()
    assert gitignore.is_file()
    assert gitignore.read_text(encoding="utf-8") == (
        "# Automatically created by Intuition.\n*"
    )

    # 正しく一番古いファイルが消えているのかのテスト
    path = setup(project_root=workspace)

    file_count = sum(p.is_file() for p in (space / "communications").iterdir())

    assert path.exists()
    assert path.is_file()
    assert path.name == "10.json"
    assert file_count == 10

    # clean=Trueとしたときのテスト
    dummy_files = [
        space / "tmp/tmp.txt",
        space / "communications/tmp.txt",
    ]

    create_files_from_dict(dummy_files, allow_relative=True)

    path = setup(True, project_root=workspace)

    assert path.exists()
    assert path.is_file()
    for f in dummy_files:
        assert not f.exists()
