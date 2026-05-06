from dataclasses import dataclass

type name = str
type description = str
type url = str
type CommonSyntax = tuple[name, url, description]


@dataclass
class Tool:
    name: str
    category: str
    description: str

    # trust-related
    source: str  # GitHub / website
    install_method: str  # brew / curl / cargo / npm
    official: bool  # known official source
    verified: bool = False  # checksum/signature available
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
