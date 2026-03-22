import json
from datetime import datetime, timezone


def build_manifest(posts):
    return {
        "exported_at": datetime.now(timezone.utc).isoformat(),
        "count": len(posts),
        "posts": [
            {
                "title": post["title"],
                "subreddit": post["subreddit"],
                "url": post["url"],
                "created_utc": post["created_utc"],
            }
            for post in posts
        ],
    }


def write_manifest_file(posts, output_dir):
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename = f"manifest_{date_str}.json"
    path = output_dir / filename
    manifest = build_manifest(posts)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    return path
