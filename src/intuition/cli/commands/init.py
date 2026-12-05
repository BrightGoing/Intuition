from importlib.metadata import version
from pathlib import Path

import tomli_w
import typer

from intuition.cli.utils import create_file


def init(path: Path):
    start_path = f"tool/{path.name}/core.itex"
    intuition_version = version("intuition")

    data = {"project": {"start": start_path, "version": intuition_version}}

    dir = create_file(path / start_path)

    typer.echo(f"Created: {dir}")

    with open(path / "assupose.toml", "wb") as f:
        tomli_w.dump(data, f)
