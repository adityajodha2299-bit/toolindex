import requests

from toolindex.importers.awesome_generic import GenericAwesomeImporter
from toolindex.models import Tool


def import_awesome() -> list[Tool]:

    url = "https://raw.githubusercontent.com/sindresorhus/awesome/main/readme.md"

    text = requests.get(url, timeout=10).text
    return GenericAwesomeImporter().parse(text)
