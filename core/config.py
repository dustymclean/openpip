from pathlib import Path
import os
import yaml
from dotenv import load_dotenv
from core.paths import PROJECT_ROOT, resolve_path

load_dotenv(PROJECT_ROOT / ".env")

DEFAULT_CONFIG = PROJECT_ROOT / "configs" / "settings.yaml"

def load_config(config_path: str | Path | None = None) -> dict:
    path = resolve_path(config_path or DEFAULT_CONFIG)
    if not path.exists():
        raise FileNotFoundError(f"Missing config file: {path}")

    with open(path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f) or {}

    env_model = os.getenv("OPENPIP_MODEL")
    if env_model:
        config.setdefault("app", {})["default_model"] = env_model

    return config
