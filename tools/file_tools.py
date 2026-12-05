from pathlib import Path
import pandas as pd
from pypdf import PdfReader
from core.paths import resolve_path, within_directory

def list_inbox(config: dict) -> str:
    inbox = resolve_path(config["paths"]["inbox_dir"])
    inbox.mkdir(parents=True, exist_ok=True)
    files = sorted([p for p in inbox.iterdir() if p.is_file()])
    if not files:
        return "Inbox is empty."
    lines = ["# Inbox files", ""]
    for p in files:
        lines.append(f"- {p.name} ({p.stat().st_size:,} bytes)")
    return "\n".join(lines)

def read_pdf_preview(path: Path, max_chars: int) -> str:
    reader = PdfReader(str(path))
    text = []
    for i, page in enumerate(reader.pages[:10]):
        text.append(f"\n--- Page {i+1} ---\n")
        text.append(page.extract_text() or "")
    return "\n".join(text)[:max_chars]

def inspect_inbox_file(config: dict, filename: str | None) -> str:
    if not filename:
        return "No file provided. Use --file filename.ext"

    inbox = resolve_path(config["paths"]["inbox_dir"])
    path = within_directory(inbox, filename)

    if not path.exists():
        return f"File not found in inbox: {filename}"

    max_chars = int(config.get("safety", {}).get("max_file_preview_chars", 12000))
    suffix = path.suffix.lower()

    if suffix in [".txt", ".md", ".html", ".css", ".js", ".json", ".py", ".yaml", ".yml"]:
        return path.read_text(encoding="utf-8", errors="ignore")[:max_chars]

    if suffix == ".pdf":
        return read_pdf_preview(path, max_chars)

    if suffix in [".csv", ".xlsx", ".xls"]:
        if suffix == ".csv":
            df = pd.read_csv(path)
        else:
            df = pd.read_excel(path)
        return (
            f"# Table preview: {filename}\n\n"
            f"Rows: {len(df)}\n"
            f"Columns: {len(df.columns)}\n\n"
            f"Columns:\n{list(df.columns)}\n\n"
            f"Preview:\n{df.head(20).to_markdown(index=False)}"
        )

    return f"Unsupported file type for preview: {suffix}"
