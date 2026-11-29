from pathlib import Path

import tomli_w

from mathramming.utils import make_file


def inti(path: Path):
    start_path = f"tool/{path.name}/core.mar"
    data = {
        "project": {
            "start": start_path,
            "edition": "0.0.0"
        }
    }
    
    make_file(path / start_path)
    with open(path / "assupose.toml", "wb") as f:
        tomli_w.dump(data, f)