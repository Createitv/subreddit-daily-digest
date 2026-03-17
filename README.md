# SubredditDailyDigest

A personal-use Python script that generates a daily summary of top posts from a small set of subreddits.

## Purpose

This tool helps me stay up to date with my favorite Reddit communities by creating a simple daily digest of the most popular posts, so I can quickly catch up on what I missed without spending excessive time browsing.

## Features

- Retrieves top daily posts from a configurable list of subreddits
- Read-only: does not post, comment, vote, or interact with Reddit
- Minimal API usage (~10 requests per day)
- Outputs a simple text summary for personal reading
- Respects Reddit API rate limits with built-in delays

## Setup

1. Install dependencies:

```bash
pip install praw python-dotenv
```

2. Copy `.env.example` to `.env` and fill in your Reddit API credentials:

```bash
cp .env.example .env
```

3. Edit `.env` with your credentials:

```
REDDIT_CLIENT_ID=your_client_id_here
REDDIT_CLIENT_SECRET=your_client_secret_here
```

4. (Optional) Edit the subreddit list in `digest.py` to match your interests.

5. Run:

```bash
python digest.py
```

The digest will be saved to `digest.txt` in the current directory.

## How It Works

1. Authenticates with Reddit's Data API via OAuth2 using PRAW
2. Queries `GET /r/{subreddit}/top?t=day` for each configured subreddit
3. Collects only public post metadata: title, score, comment count, and URL
4. Formats everything into a readable text summary
5. Saves the summary as a local text file (overwrites daily, no data accumulation)

## API Usage

- Runs once per day (manually or via cron)
- ~5-10 API requests per run (one per subreddit)
- Implements 1-second delay between requests
- Well within Reddit's 100 QPM rate limit

## Privacy & Compliance

- Only collects publicly available post metadata (title, score, URL, comment count)
- No user profile data is collected or stored
- No comment text is collected
- No data is shared with any third party
- No data is used for AI/ML model training
- No attempts to identify or de-anonymize users
- Complies with Reddit's [Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy)
- Complies with Reddit's Developer Terms and Data API Terms

## License

MIT
