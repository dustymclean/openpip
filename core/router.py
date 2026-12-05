from core.reports import write_report
from core.connectors import discover_connectors, run_connector_action
from tools.file_tools import list_inbox, inspect_inbox_file
from tools.table_tools import compare_tables

def list_connectors(config: dict) -> str:
    manifests = discover_connectors(config)
    lines = ["# Available connectors", ""]
    for m in manifests:
        lines.append(f"- **{m.get('id')}**: {m.get('name')} — {m.get('description', '')}")
    return "\n".join(lines)

def run_tool(config: dict, tool_name: str, **kwargs):
    if tool_name == "write_report":
        return write_report(config, kwargs.get("title", "Untitled Report"), kwargs.get("body", ""))

    if tool_name == "list_inbox":
        return list_inbox(config)

    if tool_name == "inspect_inbox_file":
        return inspect_inbox_file(config, kwargs.get("file"))

    if tool_name == "compare_tables":
        return compare_tables(
            config=config,
            old_file=kwargs.get("old"),
            new_file=kwargs.get("new"),
            key=kwargs.get("key"),
        )

    if ":" in tool_name:
        connector_id, action_name = tool_name.split(":", 1)
        return run_connector_action(config, connector_id, action_name, **kwargs)

    raise ValueError(f"Unknown tool: {tool_name}")
