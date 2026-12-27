from importlib.metadata import version
from typing import TYPE_CHECKING

import tomli_w
import typer
from rich import print as rprint

from intuition.cli.utils import create_file

if TYPE_CHECKING:
    from pathlib import Path


def init(path: Path) -> None:
    if not path.exists():
        rprint(f"[red]Error: {path} does not exist.[/red]")
        raise typer.Exit(code=1)

    start_path = f"tool/{path.name}/core.itex"
    intuition_version = version("intuition")

    data = {"project": {"start": start_path, "version": intuition_version}}

    target_dir = create_file(path / start_path, allow_relative=True)

    with (path / "assupose.toml").open("wb") as f:
        tomli_w.dump(data, f)

    rprint(f"[green]Created: {target_dir}[/green]")
