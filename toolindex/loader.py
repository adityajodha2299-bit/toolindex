import json
from pathlib import Path

from toolindex.importers.awsome import import_awesome
from toolindex.models import Tool


def load_tools(debug: bool = False) -> list[Tool]:
    if debug:
        print("Loading tools...")
        path = Path(__file__).parent / "data" / "tools.json"

        with path.open("r") as f:
            _data = json.load(f)

        return [
            Tool(
                name=t["name"],
                category=t["category"],
                description=t["description"],
                tags=t.get("tags"),
                source=t["source"],
                install_method=t["install_method"],
                official=t["official"],
                verified=t.get("verified", False),
            )
            for t in _data
        ]

    return list(import_awesome())
