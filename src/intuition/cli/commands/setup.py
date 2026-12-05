import json
from pathlib import Path
from shutil import rmtree

from intuition.cli.settings import PROJECT_ROOT
from intuition.cli.utils import create_directory


def setup(clean: bool = False, *, project_root: Path = PROJECT_ROOT) -> Path:
    space = project_root / "space"
    if clean and space.exists():
        rmtree(space)

    dir = create_directory(space / "communications")
    file_count = sum(p.is_file() for p in dir.iterdir())

    with open(space / ".gitignore", "w") as f:
        f.write("# Automatically created by Intuition.\n*")

    if file_count > 0:
        stems: list[int] = [int(p.stem) for p in dir.iterdir()]
        max_communications = json.loads(
            (project_root / "settings.json").read_text(encoding="utf-8")
        ).get("max_communications")

        print(f"ああああ: {file_count}/{max_communications}")
        if file_count == max_communications:
            path = dir / f"{min(stems)}.json"
            path.unlink()

        path = dir / f"{max(stems) + 1}.json"
    else:
        path = dir / "0.json"

    path.touch()

    return path
