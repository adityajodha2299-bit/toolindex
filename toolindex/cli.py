from webbrowser import open as web_open

import typer
from rich.console import Console
from rich.table import Table

from toolindex.cli_helper import get_danger_colour_to_str, trust_score
from toolindex.loader import load_tools
from toolindex.search import search_tools

app = typer.Typer()
console = Console()


@app.command()
def list():
    """List all tools"""
    tools = load_tools()
    table = Table(title="Toolindex")
    table.add_column("Name", style="cyan")
    table.add_column("Url", style="magenta")
    table.add_column("Description", style="white")

    for t in tools:
        table.add_row(t.name, t.source, t.description)

    console.print(table)


@app.command()
def search(
    query: str | None = typer.Argument(None, help="Search query"),
    lang: str | None = typer.Argument(None, help="Filter by language"),
):
    """Search tools"""
    if not query:
        typer.echo("Please provide a search query or language filter")
        return

    if lang:
        pass

    tools = load_tools()
    results = search_tools(tools, query)

    if not results:
        typer.echo("No tools found 😢")
        return

    table = Table(title="Toolindex Results", highlight=True)

    table.add_column("Name", style="cyan")
    table.add_column("url", style="magenta")
    table.add_column("Description", style="white")
    table.add_column("Trust", justify="left")

    for t in results:
        if query.lower() not in t.name.lower() and query.lower() not in t.description.lower():
            continue
        trust = get_danger_colour_to_str(trust_score(t))
        table.add_row(t.name, t.source, t.description, trust)

    console.print(table)


@app.command()
def jump(name: str = typer.Argument(..., help="Name of the tool to jump to")):
    """Jump to a tool's GitHub page"""
    table = Table(title="Toolindex Results", highlight=True)

    table.add_column("Name", style="cyan")
    table.add_column("url", style="magenta")
    table.add_column("Description", style="white")
    table.add_column("Trust", justify="left")

    tools = load_tools()
    for t in tools:
        if name.lower() in t.name.lower():
            trust = get_danger_colour_to_str(trust_score(t))
            table.add_row(t.name, t.source, t.description, trust)
            trust = get_danger_colour_to_str(trust_score(t))

            # open the url in the browser
            web_open(t.source)
            break
    else:
        typer.echo("Tool not found 😢")
        return
    console.print(table)


if __name__ == "__main__":
    app()
