from abc import ABC, abstractmethod
from pathlib import Path
import httpx
from models import Link

# =====================================================================
# 1. Base Class / Interface (using Abstract Base Classes)
# =====================================================================
class LinkChecker(ABC):
    @abstractmethod
    async def check(self, link: Link) -> bool:
        """
        Takes a Link object and returns True if valid, False if broken.
        Every subclass MUST implement this method.
        """
        pass


# =====================================================================
# 2. Local Link Checker (checks files on your computer)
# =====================================================================
class LocalLinkChecker(LinkChecker):
    async def check(self, link: Link) -> bool:
        # Find the folder containing the file we are checking
        source_dir = Path(link.source_file).parent
        
        # Clean the target (remove URL queries like ?v=1 and anchors like #setup)
        clean_target = link.target.split('?')[0].split('#')[0]
        
        # Combine them to get the absolute path of the target file
        target_path = (source_dir / clean_target).resolve()
        
        # Returns True if the file exists on disk
        return target_path.exists()


# =====================================================================
# 3. Remote Link Checker (checks websites on the internet)
# =====================================================================
class RemoteLinkChecker(LinkChecker):
    def __init__(self, timeout: float = 5.0):
        self.timeout = timeout

    async def check(self, link: Link) -> bool:
        # Create an async HTTP client
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                # 1. Try a HEAD request first (very fast, doesn't download the page body)
                response = await client.head(link.target, follow_redirects=True)
                
                # 2. If HEAD fails (some servers block HEAD), retry with GET
                if response.is_error:
                    response = await client.get(link.target, follow_redirects=True)
                
                # Returns True if status code is successful (200-399)
                return not response.is_error
            except httpx.HTTPError:
                # If network timeout or site doesn't exist
                return False