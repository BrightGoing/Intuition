import tomllib
from importlib.metadata import version
from pathlib import Path

from intuition.cli.commands.init import init


def test_int(tmp_path: Path, capsys) -> None:
    project_dir = tmp_path / "test"

    init(project_dir)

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
