# extractors.py
import re
from pathlib import Path
from typing import List
from models import Link

class MarkdownLinkExtractor: 
    # Fixed Regex: Captures group(1) for text, and group(2) for the URL
    LINK_REGEX = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')

    def extract(self, file_path: Path) -> List[Link]:
        """
        Reads a markdown file line-by-line and extracts all links.
        """
        links = []

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, start=1):
                    for match in self.LINK_REGEX.finditer(line):
                        # Now group(2) will correctly get the link target URL/Path
                        target = match.group(2).strip()

                        if target.startswith('#'):
                            continue

                        link_obj = Link(
                            target=target,
                            source_file=str(file_path),
                            line_number=line_num
                        )
                        links.append(link_obj)
        except Exception as e:
            # Fixed (file_path) to {file_path}
            print(f"Error reading file {file_path}: {e}")

        return links