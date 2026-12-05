from pathlib import Path
import importlib.util
import yaml
from core.paths import resolve_path

class ConnectorError(Exception):
    pass

def load_manifest(connector_dir: Path) -> dict | None:
    manifest_path = connector_dir / "manifest.yaml"
    if not manifest_path.exists():
        return None
    with open(manifest_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    data["_path"] = str(connector_dir)
    return data

def discover_connectors(config: dict) -> list[dict]:
    connectors_dir = resolve_path(config["paths"]["connectors_dir"])
    manifests = []
    for child in sorted(connectors_dir.iterdir()):
        if child.is_dir():
            manifest = load_manifest(child)
            if manifest:
                manifests.append(manifest)
    return manifests

def get_connector_by_id(config: dict, connector_id: str) -> dict:
    for manifest in discover_connectors(config):
        if manifest.get("id") == connector_id:
            return manifest
    raise ConnectorError(f"Connector not found: {connector_id}")

def _load_actions_module(connector_path: str):
    actions_path = Path(connector_path) / "actions.py"
    if not actions_path.exists():
        raise ConnectorError(f"No actions.py found for connector at {connector_path}")

    spec = importlib.util.spec_from_file_location(f"openpip_connector_{Path(connector_path).name}", actions_path)
    if spec is None or spec.loader is None:
        raise ConnectorError(f"Could not load connector actions: {actions_path}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def run_connector_action(config: dict, connector_id: str, action_name: str, **kwargs):
    enabled = config.get('connectors', {}).get('enabled', [])
    if connector_id not in enabled:
        raise ConnectorError(f"Connector '{connector_id}' is not enabled")
    manifest = get_connector_by_id(config, connector_id)
    if action_name.startswith('_'):
        raise ConnectorError('Private connector actions are not available')
    module = _load_actions_module(manifest["_path"])
    if not hasattr(module, action_name):
        raise ConnectorError(f"Connector '{connector_id}' has no action '{action_name}'")
    action = getattr(module, action_name)
    return action(config=config, **kwargs)
