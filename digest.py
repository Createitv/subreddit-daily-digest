"""
SubredditDailyDigest - Personal daily summary of top Reddit posts.

A read-only script that retrieves top daily posts from a small set of
public subreddits and generates a simple text digest for personal use.

Usage:
    python digest.py

Output:
    digest.txt - A formatted text file with today's top posts.
"""

import os
import time
from datetime import datetime

import praw
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# Subreddits to include in the daily digest (public subreddits only)
SUBREDDITS = [
    "programming",
    "python",
    "technology",
]

# Number of top posts to retrieve per subreddit
POSTS_PER_SUBREDDIT = 10

# Delay between API requests (seconds) to respect rate limits
REQUEST_DELAY = 1.0

# Output file path
OUTPUT_FILE = "digest.txt"


# ---------------------------------------------------------------------------
# Reddit client
# ---------------------------------------------------------------------------

def get_reddit_client():
    """Create and return an authenticated Reddit client."""
    return praw.Reddit(
        client_id=os.environ.get("REDDIT_CLIENT_ID"),
        client_secret=os.environ.get("REDDIT_CLIENT_SECRET"),
        user_agent="python:SubredditDailyDigest:v1.0 (by /u/AdSuita2ble)",
    )


# ---------------------------------------------------------------------------
# Data retrieval
# ---------------------------------------------------------------------------

def get_top_posts(reddit, subreddit_name, limit=POSTS_PER_SUBREDDIT):
    """Retrieve the top daily posts from a subreddit.

    Only collects public post metadata: title, score, comment count, and URL.
    No user profile data or comment text is collected.
    """
    subreddit = reddit.subreddit(subreddit_name)
    posts = []

    for post in subreddit.top(time_filter="day", limit=limit):
        posts.append({
            "title": post.title,
            "score": post.score,
            "comments": post.num_comments,
            "url": f"https://reddit.com{post.permalink}",
        })

    return posts


# ---------------------------------------------------------------------------
# Digest generation
# ---------------------------------------------------------------------------

def generate_digest(reddit, subreddit_list):
    """Generate a formatted text digest from multiple subreddits."""
    today = datetime.now().strftime("%B %d, %Y")
    lines = [
        f"Daily Digest - {today}",
        "=" * 50,
        "",
    ]

    for i, sub_name in enumerate(subreddit_list):
        if i > 0:
            # Respect rate limits between requests
            time.sleep(REQUEST_DELAY)

        print(f"Fetching top posts from r/{sub_name}...")
        posts = get_top_posts(reddit, sub_name)

        lines.append(f"## r/{sub_name} (Top {len(posts)} today)")
        lines.append("-" * 40)

        if not posts:
            lines.append("  No posts found for today.")
        else:
            for j, post in enumerate(posts, 1):
                lines.append(
                    f"  {j}. [Score: {post['score']:,} | "
                    f"{post['comments']} comments]"
                )
                lines.append(f"     \"{post['title']}\"")
                lines.append(f"     {post['url']}")
                lines.append("")

        lines.append("")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    """Run the daily digest generation."""
    print("SubredditDailyDigest - Starting...")
    print(f"Subreddits: {', '.join(SUBREDDITS)}")
    print()

    reddit = get_reddit_client()
    digest = generate_digest(reddit, SUBREDDITS)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(digest)

    print(f"Digest saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
