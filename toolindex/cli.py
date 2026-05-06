import typer

from toolindex.loader import load_tools
from toolindex.search import search_tools

app = typer.Typer()


@app.command()
def list():
    """List all tools"""
    tools = load_tools()
    for t in tools:
        typer.echo(f"- {t.name} ({t.category}) → {t.description}")


@app.command()
def search(
    query: str,
    lang: str | None = typer.Option(None, "--lang", "-l", help="Filter by language"),
):
    """Search tools"""
    tools = load_tools()
    results = search_tools(tools, query)

    if not results:
        typer.echo("No tools found 😢")
        return

    for t in results:
        if lang and t.category.lower() != lang.lower():
            continue
        typer.echo(f"- {t.name} → {t.description}")


if __name__ == "__main__":
    app()
