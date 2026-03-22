from html import escape

BOOKMARK_HEADER = """<!DOCTYPE NETSCAPE-Bookmark-file-1>
<!-- This is an automatically generated file.
     It will be read and overwritten.
     DO NOT EDIT! -->
<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">
<TITLE>Bookmarks</TITLE>
<H1>Bookmarks</H1>
<DL><p>
    <DT><H3>Reddit Saved</H3>
    <DL><p>
"""

BOOKMARK_FOOTER = """    </DL><p>
</DL><p>
"""


def generate_bookmarks_html(posts):
    lines = [BOOKMARK_HEADER]
    for post in posts:
        title = escape(post["title"])
        url = escape(post["url"])
        add_date = int(post.get("created_utc", 0))
        lines.append(
            f'        <DT><A HREF="{url}" ADD_DATE="{add_date}">{title}</A>\n'
        )
    lines.append(BOOKMARK_FOOTER)
    return "".join(lines)


def write_bookmarks_file(posts, output_path):
    html = generate_bookmarks_html(posts)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)
