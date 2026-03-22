import json
from datetime import datetime
from pathlib import Path

from src.manifest import build_manifest, write_manifest_file


def test_build_manifest_structure():
    posts = [
        {
            "title": "Post 1",
            "url": "https://reddit.com/r/a/comments/1/post_1",
            "subreddit": "a",
            "created_utc": 1700000000,
        },
        {
            "title": "Post 2",
            "url": "https://reddit.com/r/b/comments/2/post_2",
            "subreddit": "b",
            "created_utc": 1700000001,
        },
    ]
    manifest = build_manifest(posts)
    assert manifest["count"] == 2
    assert len(manifest["posts"]) == 2
    assert manifest["posts"][0]["subreddit"] == "a"
    assert "exported_at" in manifest


def test_write_manifest_file(tmp_path):
    posts = [
        {
            "title": "Post",
            "url": "https://reddit.com/r/x/comments/1/post",
            "subreddit": "x",
            "created_utc": 1700000000,
        }
    ]
    path = write_manifest_file(posts, tmp_path)
    assert path.exists()
    date_str = datetime.now().strftime("%Y-%m-%d")
    assert date_str in path.name
    data = json.loads(path.read_text())
    assert data["count"] == 1
