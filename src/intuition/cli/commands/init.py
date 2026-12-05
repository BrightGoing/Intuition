from importlib.metadata import version
from pathlib import Path

import tomli_w
import typer
from rich import print

from intuition.cli.utils import create_file


def init(path: Path):
    if not path.exists():
        print(f"[red]Error: {path} does not exist.[/red]")
        raise typer.Exit(code=1)

    start_path = f"tool/{path.name}/core.itex"
    intuition_version = version("intuition")

    data = {"project": {"start": start_path, "version": intuition_version}}

    dir = create_file(path / start_path, allow_relative=True)

    with open(path / "assupose.toml", "wb") as f:
        tomli_w.dump(data, f)

    print(f"[green]Created: {dir}[/green]")
