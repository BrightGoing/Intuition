from typing import TYPE_CHECKING

from typer.testing import CliRunner

from intuition.cli.cli import PROJECT_ROOT, app

if TYPE_CHECKING:
    from pathlib import Path

    import pytest

runner = CliRunner()


def prepare_workspace(tmp_path: Path) -> None:
    settings = PROJECT_ROOT / "settings.json"
    (tmp_path / "settings.json").write_text(
        settings.read_text(encoding="utf-8"),
        encoding="utf-8",
    )


# 通常のbuildコマンドのテスト
def test_build(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    prepare_workspace(tmp_path)
    result = runner.invoke(app, ["build"])

    assert result.exit_code == 0


# cleanを有効にしたときのbuildコマンドのテスト
def test_build_clean(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    prepare_workspace(tmp_path)
    result = runner.invoke(app, ["build", "--clean"])

    assert result.exit_code == 0


# 無効なオプションを指定したときのbuildコマンドのテスト
def test_build_invalid_option(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    result = runner.invoke(app, ["build", "--invalid"])

    assert result.exit_code != 0


# initコマンドのテスト
def test_init(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    target_dir = tmp_path / "test_project"
    target_dir.mkdir()
    monkeypatch.chdir(target_dir)

    result = runner.invoke(app, ["init"])

    assert result.exit_code == 0
    assert (target_dir / "assupose.toml").exists()


# newコマンドのテスト
def test_new(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["new", "test_project"])

    assert result.exit_code == 0
    assert (tmp_path / "test_project" / "assupose.toml").exists()
