from pathlib import Path
from shutil import rmtree


def clean_directory(dir_name: str | Path) -> None:
    dir = Path(dir_name)

    if not dir.is_dir():
        print(f"'{dir_name}' is not a directory.")
        return

    if not dir.exists():
        print(f"Directory '{dir_name}' does not exist.")
        return

    rmtree(dir)


def create_directory(dir_name: str | Path) -> Path:
    dir = Path(dir_name)
    dir.mkdir(parents=True, exist_ok=True)

    return dir


def create_file(file_path: str | Path) -> Path:
    file = Path(file_path)
    file.parent.mkdir(parents=True, exist_ok=True)
    file.touch(exist_ok=True)

    return file


def create_files_from_dict(file_paths: list[Path]) -> dict[str, Path]:
    results = {}
    for path in file_paths:
        results[path.name] = create_file(path)

    return results
