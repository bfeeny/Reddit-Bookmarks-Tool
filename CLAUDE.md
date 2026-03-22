# Reddit Bookmarks Tool

## Overview
CLI tool that exports Reddit saved links to a Safari-compatible bookmarks HTML file and a dated manifest file.

## Tech Stack
- **Language**: Python 3.11+
- **Reddit API**: PRAW (Python Reddit API Wrapper)
- **Output formats**: Netscape Bookmark File Format (Safari-compatible HTML), JSON manifest

## Project Structure
```
├── src/
│   ├── __init__.py
│   ├── main.py           # CLI entrypoint
│   ├── reddit_client.py  # Reddit API interaction via PRAW
│   ├── bookmarks.py      # Safari bookmark HTML generation
│   └── manifest.py       # Manifest file generation
├── output/               # Generated files go here (gitignored)
├── tests/
│   ├── __init__.py
│   ├── test_bookmarks.py
│   └── test_manifest.py
├── requirements.txt
├── .env.example          # Template for Reddit API credentials
└── CLAUDE.md
```

## Configuration
Reddit API credentials are loaded from environment variables or a `.env` file:
- `REDDIT_CLIENT_ID`
- `REDDIT_CLIENT_SECRET`
- `REDDIT_USERNAME`
- `REDDIT_PASSWORD`

## Output Files
- **Bookmarks**: `output/reddit_bookmarks.html` — Netscape Bookmark File Format, importable by Safari
- **Manifest**: `output/manifest_YYYY-MM-DD.json` — JSON file containing post title, subreddit, URL, and saved date for each bookmark

## Commands
- `python -m src.main` — Run the tool
- `pytest` — Run tests

## Development Notes
- Keep PRAW interaction isolated in `reddit_client.py`
- Bookmark HTML must use the exact Netscape format header for Safari compatibility
- Manifest filenames always include the current date
- All output goes to `output/` directory
