from core.config import load_config
from core.connectors import discover_connectors

def test_discover_connectors():
    config = load_config()
    connectors = discover_connectors(config)
    ids = [c["id"] for c in connectors]
    assert "local_files" in ids
    assert "pixies_pantry" in ids
