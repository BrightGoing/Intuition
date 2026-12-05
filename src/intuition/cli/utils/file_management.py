from pathlib import Path


def create_directory(dir_path: str | Path, allow_relative: bool = False) -> Path:
    dir = Path(dir_path)

    if not dir.is_absolute() and not allow_relative:
        raise ValueError(
            f"Path {dir} is not an absolute path."
        )

    if dir.exists() and not dir.is_dir():
        raise ValueError(
            f"Path {dir} is not a directory."
        )
            
    dir.mkdir(parents=True, exist_ok=True)

    return dir


def create_file(file_path: str | Path, allow_relative: bool = False) -> Path:
    file = Path(file_path)
    
    if not file.is_absolute() and not allow_relative:
        raise ValueError(
            f"Path {file} is not an absolute path."
        )
    
    if file.exists() and not file.is_file():
        raise ValueError(
            f"Path {file} is not a file."
        )
    
    file.parent.mkdir(parents=True, exist_ok=True)
    file.touch(exist_ok=True)

    return file


def create_files_from_dict(file_paths: list[Path], allow_relative: bool = False) -> dict[str, Path]:
    results = {}
    for path in file_paths:
        results[path.name] = create_file(path, allow_relative=allow_relative)

    return results
