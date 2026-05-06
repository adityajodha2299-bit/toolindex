import json
from pathlib import Path

from toolindex.config import Tools


def load_tools():
    path = Path(__file__).parent / "data" / "tools.json"

    with path.open("r") as f:
        _data = json.load(f)

    return [
        Tools(
            name=t["name"], category=t["category"], description=t["description"], tags=t.get("tags")
        )
        for t in _data
    ]
