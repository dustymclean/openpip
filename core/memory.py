from core.paths import resolve_path

def load_memory(config: dict) -> str:
    memory_path = resolve_path(config["paths"]["memory_file"])
    if not memory_path.exists():
        return ""
    return memory_path.read_text(encoding="utf-8", errors="ignore")

def append_memory(config: dict, title: str, body: str) -> str:
    memory_path = resolve_path(config["paths"]["memory_file"])
    memory_path.parent.mkdir(parents=True, exist_ok=True)
    block = f"\n\n## {title}\n\n{body.strip()}\n"
    with open(memory_path, "a", encoding="utf-8") as f:
        f.write(block)
    return str(memory_path)
