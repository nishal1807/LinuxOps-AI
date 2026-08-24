from pathlib import Path
from typing import List


def find_files(directory: str, pattern: str = "*") -> List[str]:
    root = Path(directory).expanduser().resolve()
    if not root.is_dir():
        raise ValueError("Search directory does not exist")
    return [str(path) for path in root.rglob(pattern) if path.is_file()]