import json
from pathlib import Path
from typing import Annotated

import typer

from .commands import cinit, cset_up
from .read_communication import read_communication
from .utils import make_directory

app = typer.Typer()

@app.command()
def build(clean: Annotated[
    bool,
    typer.Option(help="今あるキャッシュを削除してからビルドします")
] = False
):
    """marファイルをビルドします"""
    path = cset_up(clean)
    read_communication(path)

@app.command()
def set_settings(
    max_files: Annotated[
        int,
        typer.Option("--max",help="Rust,Python間の通信の最大保存ファイル数を設定")
        ] = 10,
):
    """"Mathrammingの設定値の変更"""

    data = json.loads(
            Path("settings.json").read_text(encoding="utf-8")
            ).get("max_communications")

    if max_files > 0:
        data["max_communications"] = max_files
        
@app.command()
def init():
    path = Path().cwd()
    cinit(path)

@app.command()
def new(name: str):
    path = make_directory(name)
    cinit(path)

if __name__ == "__main__":
    app()