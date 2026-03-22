from src.bookmarks import generate_bookmarks_html


def test_generates_valid_html():
    posts = [
        {
            "title": "Test Post",
            "url": "https://reddit.com/r/test/comments/abc/test_post",
            "subreddit": "test",
            "created_utc": 1700000000,
        }
    ]
    html = generate_bookmarks_html(posts)
    assert "<!DOCTYPE NETSCAPE-Bookmark-file-1>" in html
    assert "Test Post" in html
    assert 'HREF="https://reddit.com/r/test/comments/abc/test_post"' in html


def test_escapes_html_in_titles():
    posts = [
        {
            "title": "Title with <script> & \"quotes\"",
            "url": "https://reddit.com/r/test/comments/abc/test",
            "subreddit": "test",
            "created_utc": 0,
        }
    ]
    html = generate_bookmarks_html(posts)
    assert "&lt;script&gt;" in html
    assert "&amp;" in html


def test_empty_posts():
    html = generate_bookmarks_html([])
    assert "<!DOCTYPE NETSCAPE-Bookmark-file-1>" in html
    assert "Reddit Saved" in html
