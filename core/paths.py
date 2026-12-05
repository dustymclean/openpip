from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

def resolve_path(path_value: str | Path) -> Path:
    path = Path(path_value).expanduser()
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return path.resolve()


def within_directory(directory: Path, filename: str) -> Path:
    root = directory.resolve()
    path = (root / filename).resolve()
    if not path.is_relative_to(root) or path == root:
        raise ValueError('File must remain inside the configured inbox')
    return path
