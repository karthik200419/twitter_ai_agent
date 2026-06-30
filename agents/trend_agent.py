from services.reddit_service import RedditService
from logger import get_logger

logger = get_logger(__name__)


class TrendAgent:

    def __init__(self):
        self.reddit = RedditService()

    def get_trends(self):

        logger.info("Fetching Reddit trends...")

        posts = self.reddit.get_trending_posts()

        trends = []

        for post in posts:

            trends.append({
                "topic": post["title"],
                "score": post["score"]
            })

        return trends