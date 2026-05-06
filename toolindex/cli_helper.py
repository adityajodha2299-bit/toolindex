from rich.console import Console

from toolindex.models import Tool

console = Console()


def trust_score(tool: Tool) -> list[str]:
    score = []
    if tool.official:
        score.append("✔ Official")
    else:
        score.append("⚠ Unofficial")
    if tool.install_method == "brew":
        score.append("✔ 🍺 Brew")
    else:
        score.append(f"⚠ {tool.install_method} Install")
    if tool.verified:
        score.append("✔ Verified")
    else:
        score.append("⚠ Unverified")
    return score


def get_danger_colour_to_str(text: list[str]) -> str:
    temp = []
    for t in text:
        if "⚠" in t:
            temp.append(f"[red]{t}[/red]")
        else:
            temp.append(f"[green]{t}[/green]")
    return ", ".join(temp)
