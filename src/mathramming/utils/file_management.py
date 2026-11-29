from pathlib import Path
from shutil import rmtree


def clean_directory(dir_name: str) -> None:
    dir = Path(dir_name)
    
    if not dir.is_dir():
        print(f"'{dir_name}' is not a directory.")
        return
    
    if not dir.exists():
        print(f"Directory '{dir_name}' does not exist.")
        return

    rmtree(dir)

def make_directory(dir_name: str) -> Path:
    dir = Path(dir_name)
    dir.mkdir(parents=True, exist_ok=True)
    
    return dir

def make_file(file_path: str | Path) -> Path:
    file = Path(file_path)
    file.parent.mkdir(parents=True, exist_ok=True)
    file.touch(exist_ok=True)
    
    return file

def make_files_from_dict(file_path: list[Path]) -> dict[str, Path]:
    results = {}
    for path in file_path:
        results[path.name] = make_file(path)
    
    return results