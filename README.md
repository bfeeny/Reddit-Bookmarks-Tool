# Reddit Bookmarks Tool

Export your Reddit saved links to a Safari-compatible bookmarks file and a dated JSON manifest.

## Setup

1. Clone and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and fill in your Reddit API credentials:
   ```bash
   cp .env.example .env
   ```

   You'll need a Reddit app — create one at https://www.reddit.com/prefs/apps/ (select "script" type).

3. Run:
   ```bash
   python -m src.main
   ```

## Output

- `output/reddit_bookmarks.html` — Import into Safari via File > Import From > Bookmarks HTML File
- `output/manifest_YYYY-MM-DD.json` — JSON manifest with post title, subreddit, URL, and timestamp
