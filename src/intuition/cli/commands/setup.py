import json
from pathlib import Path
from shutil import rmtree

from intuition.cli.utils import create_directory


def _create_communications(clean: bool, paths: dict[str, Path]) -> Path:
    space = paths["space"]
    if clean and space.exists():
        rmtree(space)

    target_dir = create_directory(space / "communications")
    file_count = sum(p.is_file() for p in target_dir.iterdir())

    (space / ".gitignore").write_text(
        "# Automatically created by Intuition.\n*",
        encoding="utf-8",
    )

    if file_count > 0:
        stems: list[int] = [int(p.stem) for p in target_dir.iterdir()]
        max_communications = json.loads(
            paths["setting"].read_text(encoding="utf-8"),
        ).get("max_communications")

        if file_count == max_communications:
            path = target_dir / f"{min(stems)}.json"
            path.unlink()

        path = target_dir / f"{max(stems) + 1}.json"
    else:
        path = target_dir / "0.json"

    path.touch()

    return path


def _reset_directory(path: Path) -> None:
    if path.exists() and not path.is_dir():
        msg = f"{path} is not a directory."
        raise ValueError(msg)

    if path.exists():
        rmtree(path)

    create_directory(path)


def _init_subdirectory(space: Path) -> None:
    _reset_directory(space / "preprocess")


def setup(clean: bool = False, *, project_root: Path | None = None) -> Path:
    if project_root is None:
        project_root = Path.cwd()

    space = project_root / "space"

    _init_subdirectory(space / "preprocess")
    _init_subdirectory(space / "inputs")

    return _create_communications(
        clean,
        {"space": space, "setting": project_root / "settings.json"},
    )
