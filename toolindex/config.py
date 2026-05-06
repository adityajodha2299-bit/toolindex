from dataclasses import dataclass


@dataclass
class Tools:
    name: str
    category: str
    description: str
    tags: list[str] | None = None

    def matches(self, query: str) -> bool:
        """Simple search logic inside the object"""
        query = query.lower()

        return (
            query in self.name.lower()
            or query in self.description.lower()
            or query in self.category.lower()
            or (self.tags is not None and any(query in tag.lower() for tag in self.tags))
        )
