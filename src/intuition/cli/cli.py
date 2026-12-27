import json
from pathlib import Path
from typing import Annotated

import typer

from .commands import cinit, csetup
from .read_communication import read_communication
from .settings import PROJECT_ROOT
from .utils import create_directory

app = typer.Typer()


@app.command()
def build(
    clean: Annotated[
        bool,
        typer.Option(help="今あるキャッシュを削除してからビルドします"),
    ] = False,
) -> None:
    """itexファイルをビルドします."""
    path = csetup(clean)
    read_communication(path)


@app.command()
def set_settings(
    max_files: Annotated[
        int,
        typer.Option("--max", help="Rust,Python間の通信の最大保存ファイル数を設定"),
    ] = 10,
) -> None:
    """Intuitionの設定値の変更."""
    # 変数名と同じキーがあればそこに入れるがないならエラー
    path = PROJECT_ROOT / "settings.json"
    data = json.loads(path.read_text(encoding="utf-8")).get("max_communications")

    if max_files > 0:
        data["max_communications"] = max_files


@app.command()
def init() -> None:
    path = Path().cwd()
    cinit(path)


@app.command()
def new(name: str) -> None:
    path = create_directory(name, allow_relative=True)
    cinit(path)


if __name__ == "__main__":
    app()
