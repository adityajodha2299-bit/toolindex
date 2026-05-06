from .config import Tools


def search_tools(tools: list[Tools], query: str):
    """Search for tools matching the query"""
    query = query.lower()

    return [tool for tool in tools if tool.matches(query)]
