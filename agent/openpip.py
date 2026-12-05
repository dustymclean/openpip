import typer
from rich.console import Console
from core.config import load_config
from core.llm import ask_local_model
from core.router import list_connectors, run_tool

app = typer.Typer(add_completion=False)
console = Console()

@app.callback(invoke_without_command=True)
def main(
    message: str = typer.Argument(None, help="Message to send to the local OpenPip model."),
    list_connectors_flag: bool = typer.Option(False, "--list-connectors", help="List connector manifests."),
    tool: str = typer.Option(None, "--tool", help="Run a built-in tool or connector action."),
    title: str = typer.Option(None, "--title", help="Report title."),
    body: str = typer.Option(None, "--body", help="Report body."),
    file: str = typer.Option(None, "--file", help="File name in inbox."),
    old: str = typer.Option(None, "--old", help="Old table file in inbox."),
    new: str = typer.Option(None, "--new", help="New table file in inbox."),
    key: str = typer.Option(None, "--key", help="Key column for table comparison."),
):
    config = load_config()

    if list_connectors_flag:
        console.print(list_connectors(config))
        raise typer.Exit()

    if tool:
        result = run_tool(
            config,
            tool,
            title=title,
            body=body,
            file=file,
            old=old,
            new=new,
            key=key,
        )
        console.print(result)
        raise typer.Exit()

    if not message:
        console.print("OpenPip is installed. Try: python -m agent.openpip 'What can you do?'")
        raise typer.Exit()

    try:
        answer = ask_local_model(config, message)
    except Exception as exc:
        console.print(f"Local AI unavailable: {exc}. Check that Ollama is running and the model is installed.", markup=False)
        raise typer.Exit(1)
    console.print(answer)

if __name__ == "__main__":
    app()
