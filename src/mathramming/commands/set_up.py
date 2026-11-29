import json
from pathlib import Path

from mathramming.utils import clean_directory, make_directory, make_files_from_dict


def set_up(clean: bool=False, is_test: bool=False) -> Path:
    if clean:
        clean_directory("space")
            
    dir = make_directory("space/communications")
    file_count = sum(p.is_file() for p in dir.iterdir())
    
    with open("space/.gitignore", "w") as f:
        f.write("# Automatically created by mathramming.\n*")
    
    if file_count > 0:    
        stems: list[int] = [int(p.stem) for p in dir.iterdir()]
        max_communications = json.loads(
            Path("src/mathramming/settings.json").read_text(encoding="utf-8")
            ).get("max_communications")
        if file_count == max_communications:
            path = dir / f"{min(stems)}.json"
            path.unlink()
        
        path = dir / f"{max(stems) + 1}.json"
    else:
        path = dir / "0.json"
    
    path.touch()
    
    dir = make_directory("space/structures")
    make_files_from_dict([dir / "variables.json",
                          dir / "functions.json"])

    return path