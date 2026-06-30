import praw
from config import Config
from logger import get_logger

logger = get_logger(__name__)


class RedditService:

    def __init__(self):
        self.reddit = praw.Reddit(
            client_id=Config.REDDIT_CLIENT_ID,
            client_secret=Config.REDDIT_CLIENT_SECRET,
            user_agent=Config.REDDIT_USER_AGENT
        )

    def get_trending_posts(self, subreddit="technology", limit=10):

        posts = []

        try:
            for post in self.reddit.subreddit(subreddit).hot(limit=limit):

                posts.append({
                    "title": post.title,
                    "score": post.score,
                    "url": post.url
                })

        except Exception as e:
            logger.error(e)

        return posts