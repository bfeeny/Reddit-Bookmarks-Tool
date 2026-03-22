import os

import praw
from dotenv import load_dotenv

load_dotenv()


def get_reddit_client():
    return praw.Reddit(
        client_id=os.environ["REDDIT_CLIENT_ID"],
        client_secret=os.environ["REDDIT_CLIENT_SECRET"],
        username=os.environ["REDDIT_USERNAME"],
        password=os.environ["REDDIT_PASSWORD"],
        user_agent="reddit-bookmarks-tool/1.0",
    )


def fetch_saved_posts(reddit):
    saved = []
    for item in reddit.user.me().saved(limit=None):
        if hasattr(item, "title"):
            saved.append(
                {
                    "title": item.title,
                    "url": f"https://reddit.com{item.permalink}",
                    "subreddit": str(item.subreddit),
                    "created_utc": item.created_utc,
                }
            )
    return saved
