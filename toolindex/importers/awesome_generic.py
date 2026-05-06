# fallback parser

import re

from toolindex.models import Tool

from .base import BaseImporter, match_to_object


class GenericAwesomeImporter(BaseImporter):
    pattern = r"- \[(.*?)\]\((.*?)\) - (.*)"

    def parse(self, text: str) -> list[Tool]:
        tools: list[Tool] = []

        for line in text.splitlines():
            match = re.match(self.pattern, line)
            if match:
                name, url, desc = match.groups()
                tools.append(match_to_object(name, url, desc))

        return tools


class AltAwesomeImporter(BaseImporter):
    pattern = r"\* \[(.*?)\]\((.*?)\): (.*)"

    def parse(self, text: str) -> list[Tool]:
        tools: list[Tool] = []

        for line in text.splitlines():
            match = re.match(self.pattern, line)
            if match:
                name, url, desc = match.groups()
                tools.append(match_to_object(name, url, desc))

        return tools


def get_importer(repo_name: str):
    if "python" in repo_name:
        return GenericAwesomeImporter()
    if "node" in repo_name:
        return AltAwesomeImporter()
    return GenericAwesomeImporter()


def parse_with_fallback(text: str) -> list[Tool]:
    parsers: list[BaseImporter] = [
        GenericAwesomeImporter(),
        AltAwesomeImporter(),
    ]

    for parser in parsers:
        results = parser.parse(text)
        if results:
            return results

    return []
