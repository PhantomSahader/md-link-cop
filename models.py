from dataclasses import dataclass
from urllib.parse import urlparse
@dataclass
class Link:
    target: str
    source_file: str
    line_number: int

    @property
    def is_remote(self)-> bool:
        parsed = urlparse(self.target)
        return parsed.scheme in ('http', 'https')

    