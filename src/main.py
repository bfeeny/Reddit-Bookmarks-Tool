from pathlib import Path

from .reddit_client import get_reddit_client, fetch_saved_posts
from .bookmarks import write_bookmarks_file
from .manifest import write_manifest_file

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    print("Connecting to Reddit...")
    reddit = get_reddit_client()

    print("Fetching saved posts...")
    posts = fetch_saved_posts(reddit)
    print(f"Found {len(posts)} saved posts.")

    bookmarks_path = OUTPUT_DIR / "reddit_bookmarks.html"
    write_bookmarks_file(posts, bookmarks_path)
    print(f"Bookmarks written to {bookmarks_path}")

    manifest_path = write_manifest_file(posts, OUTPUT_DIR)
    print(f"Manifest written to {manifest_path}")


if __name__ == "__main__":
    main()
