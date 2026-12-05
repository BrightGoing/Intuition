import tomllib
from importlib.metadata import version
from pathlib import Path

from pytest import MonkeyPatch

from intuition.cli.commands.init import init


def check_assupose_toml_exists(project_dir: Path) -> None:
    core_file = project_dir / "tool" / "test" / "core.itex"
    config_file = project_dir / "assupose.toml"
    intuition_version = version("intuition")

    assert core_file.exists()
    assert tomllib.loads(config_file.read_text()) == {
        "project": {
            "start": core_file.relative_to(project_dir).as_posix(),
            "version": intuition_version,
        }
    }


# init関数のテスト
def test_init(tmp_path: Path) -> None:
    project_dir = tmp_path / "test"
    project_dir.mkdir()

    init(project_dir)

    check_assupose_toml_exists(project_dir)


# 相対パスでinit関数を呼び出すテスト
def test_init_relative_path(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    project_dir = Path("test")
    project_dir.mkdir()

    init(project_dir)

    check_assupose_toml_exists(project_dir)
