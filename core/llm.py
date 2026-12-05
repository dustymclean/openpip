import ollama
from core.memory import load_memory

SYSTEM_PROMPT = '''
You are OpenPip, a local-first AI operator.

You are not just a chatbot. Your role is to help the user:
- organize projects
- understand files
- plan work
- build reports
- design workflows
- explain technical tasks plainly
- protect private/internal data
- use local tools and connectors

Default behavior:
- Be direct.
- Use plain English.
- Prefer actionable steps.
- Warn before exposing private pricing, margin, cost, or credentials.
- Do not pretend a tool ran unless it actually ran.
'''

def ask_local_model(config: dict, user_message: str) -> str:
    model = config.get("app", {}).get("default_model", "qwen2.5:3b")
    memory = load_memory(config)
    client = ollama.Client(host="http://127.0.0.1:11434", timeout=120)
    if "cloud" in model.lower():
        raise ValueError("OpenPip accepts downloaded local Ollama models only.")
    available = client.list().models
    if not any(m.model in (model, model + ":latest") and (m.size or 0) > 0 for m in available):
        raise ValueError(f"Install the local model first: ollama pull {model}")
    response = client.chat(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "system", "content": f"Durable project memory:\n{memory}"},
            {"role": "user", "content": user_message},
        ],
    )
    return response["message"]["content"]
