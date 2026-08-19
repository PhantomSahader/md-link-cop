# main.py
import asyncio
import argparse
from pathlib import Path
from extractors import MarkdownLinkExtractor
from checkers import LocalLinkChecker, RemoteLinkChecker
from models import Link

async def main():
    # 1. Setup Command-Line Arguments
    parser = argparse.ArgumentParser(
        description="Fast, concurrent Markdown link checker for local and remote URLs."
    )
    parser.add_argument(
        "directory", 
        type=str, 
        help="The path to the directory containing markdown files to scan."
    )
    args = parser.parse_args()

    # Convert the directory string into a pathlib Path object
    target_dir = Path(args.directory)
    if not target_dir.exists():
        print(f"❌ Error: The directory '{target_dir}' does not exist.")
        exit(1)

    # 2. Find and extract links from all markdown (.md) files recursively
    extractor = MarkdownLinkExtractor()
    all_links = []
    
    # rglob finds all files matching *.md in target_dir and its subfolders
    for md_file in target_dir.rglob("*.md"):
        found = extractor.extract(md_file)
        all_links.extend(found)

    if not all_links:
        print("ℹ️ No markdown links found.")
        return

    print(f"🔍 Found {len(all_links)} links. Starting verification...\n")

    # 3. Create checkers
    local_checker = LocalLinkChecker()
    remote_checker = RemoteLinkChecker()

    broken_links = []

    # 4. Helper function to check a single link
    async def verify(link: Link):
        # Polymorphism: Select the checker based on whether it is remote or local
        checker = remote_checker if link.is_remote else local_checker
        
        is_valid = await checker.check(link)
        
        if not is_valid:
            broken_links.append(link)
            print(f"❌ BROKEN: {link.target} (in {link.source_file}:{link.line_number})")
        else:
            print(f"✅ VALID: {link.target}")

    # 5. Run all link verification tasks concurrently
    # asyncio.gather schedules all checks to run at the same time
    await asyncio.gather(*(verify(link) for link in all_links))

    # 6. Print Summary & Exit
    print("\n================== Summary ==================")
    if broken_links:
        print(f"❌ Completed with {len(broken_links)} broken link(s).")
        # Exit with code 1 so CI/CD pipelines know the build failed
        exit(1)
    else:
        print("🎉 All links are valid! Documentation is healthy.")
        # Exit with code 0 (success)
        exit(0)

if __name__ == "__main__":
    # Start the asyncio event loop and run our main function
    asyncio.run(main())