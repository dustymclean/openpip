from datetime import datetime
from uuid import uuid4
from pathlib import Path
from core.paths import resolve_path

def slugify(value: str) -> str:
    return "".join(ch.lower() if ch.isalnum() else "_" for ch in value).strip("_")[:80] or "report"

def write_report(config: dict, title: str, body: str, folder: str | None = None) -> str:
    reports_dir = resolve_path(folder or config["paths"]["reports_dir"])
    reports_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = reports_dir / f"{stamp}_{slugify(title)}_{uuid4().hex[:8]}.md"
    content = f"# {title}\n\nCreated: {datetime.now().isoformat(timespec='seconds')}\n\n{body.strip()}\n"
    path.write_text(content, encoding="utf-8")
    return str(path)
