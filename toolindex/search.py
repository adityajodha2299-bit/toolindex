from toolindex.models import Tool


def search_tools(tools: list[Tool], query: str):
    """Search for tools matching the query"""
    query = query.lower()

    return [tool for tool in tools if tool.matches(query)]
