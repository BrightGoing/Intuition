from pathlib import Path
from shutil import rmtree


def clean_directory(dir: str | Path) -> None:
    try:
        rmtree(dir)

    except FileNotFoundError:
        raise FileNotFoundError(f"{dir} is not exist.")

    except PermissionError:
        raise PermissionError("No permission to delete a folder.")

    except NotADirectoryError:
        raise NotADirectoryError(f"{dir} is not a directory.")

    except OSError as e:
        raise OSError(f"Error: {e}")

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
