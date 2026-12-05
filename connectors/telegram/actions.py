def not_implemented(config: dict, **kwargs):
    return "Telegram connector is a stub. Add credentials and implement actions.py."


def send_message(config: dict, **kwargs):
    return not_implemented(config, **kwargs)
