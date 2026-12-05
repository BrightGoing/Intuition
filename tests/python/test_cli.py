from pathlib import Path

from pytest import MonkeyPatch
from typer.testing import CliRunner

from intuition.cli.cli import app

runner = CliRunner()


# 通常のbuildコマンドのテスト
def test_build() -> None:
    result = runner.invoke(app, ["build"])

    assert result.exit_code == 0


# cleanを有効にしたときのbuildコマンドのテスト
def test_build_clean() -> None:
    result = runner.invoke(app, ["build", "--clean"])

    assert result.exit_code == 0


# 無効なオプションを指定したときのbuildコマンドのテスト
def test_build_invalid_option() -> None:
    result = runner.invoke(app, ["build", "--invalid"])

    assert result.exit_code != 0


# initコマンドのテスト
def test_init(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    dir = tmp_path / "test_project"
    dir.mkdir()
    monkeypatch.chdir(dir)

    result = runner.invoke(app, ["init"])

    assert result.exit_code == 0
    assert (dir / "assupose.toml").exists()


# newコマンドのテスト
def test_new(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["new", "test_project"])

    assert result.exit_code == 0
    assert (tmp_path / "test_project" / "assupose.toml").exists()
