from tools.file_tools import list_inbox as _list_inbox, inspect_inbox_file as _inspect

def list_inbox(config: dict, **kwargs):
    return _list_inbox(config)

def inspect_inbox_file(config: dict, file: str | None = None, **kwargs):
    return _inspect(config, file)
