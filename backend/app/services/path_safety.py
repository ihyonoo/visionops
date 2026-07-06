import shutil
from pathlib import Path


def is_relative_to(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
    except (OSError, ValueError):
        return False
    return True


def remove_managed_path(path: Path | None, managed_root: Path) -> None:
    if path is None or not is_relative_to(path, managed_root) or not path.exists():
        return
    if path.is_dir():
        shutil.rmtree(path)
        return
    path.unlink()
