# common interface for all importers

from typing import Any

from toolindex.models import Tool


class BaseImporter:
    def parse(self, *args: Any, **kwargs: Any) -> list[Tool]:
        raise NotImplementedError


def match_to_object(name: str, url: str, desc: str) -> Tool:
    return Tool(
        name=name,
        source=url,
        description=desc,
        category="unknown",
        install_method="unknown",
        official=True,
        verified=False,
        tags=[],
    )
