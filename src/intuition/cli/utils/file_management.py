from pathlib import Path


def create_directory(dir_path: str | Path, allow_relative: bool = False) -> Path:
    target_dir = Path(dir_path)

    if not target_dir.is_absolute() and not allow_relative:
        msg = f"Path {dir} is not an absolute path."
        raise ValueError(msg)

    if target_dir.exists() and not target_dir.is_dir():
        msg = f"Path {dir} is not a directory."
        raise ValueError(msg)

    target_dir.mkdir(parents=True, exist_ok=True)

    return target_dir


def create_file(file_path: str | Path, allow_relative: bool = False) -> Path:
    file = Path(file_path)

    if not file.is_absolute() and not allow_relative:
        msg = f"Path {file} is not an absolute path."
        raise ValueError(msg)

    if file.exists() and not file.is_file():
        msg = f"Path {file} is not a file."
        raise ValueError(msg)

    file.parent.mkdir(parents=True, exist_ok=True)
    file.touch(exist_ok=True)

    return file


def create_files_from_dict(
    file_paths: list[Path],
    allow_relative: bool = False,
) -> dict[str, Path]:
    results = {}
    for path in file_paths:
        results[path.name] = create_file(path, allow_relative=allow_relative)

    return results
