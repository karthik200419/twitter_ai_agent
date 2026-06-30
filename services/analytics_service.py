from logger import get_logger

from services.twitter_service import TwitterService
from database import Database

logger = get_logger(__name__)


class AnalyticsService:

    def __init__(self):

        self.twitter = TwitterService()
        self.db = Database()

    def update_post_metrics(self, tweet_id):

        logger.info(f"Fetching analytics for Tweet: {tweet_id}")

        try:

            metrics = self.twitter.get_tweet_metrics(tweet_id)

            if not metrics:
                return

            query = """
                UPDATE posts
                SET
                    likes = ?,
                    replies = ?,
                    reposts = ?,
                    quotes = ?,
                    bookmarks = ?,
                    impressions = ?
                WHERE tweet_id = ?
            """

            self.db.execute(
                query,
                (
                    metrics.get("likes", 0),
                    metrics.get("replies", 0),
                    metrics.get("reposts", 0),
                    metrics.get("quotes", 0),
                    metrics.get("bookmarks", 0),
                    metrics.get("impressions", 0),
                    tweet_id
                )
            )

            logger.info("Analytics updated.")

        except Exception:

            logger.exception("Failed updating analytics.")

    def update_all_posts(self):

        logger.info("Updating analytics for all tweets...")

        query = """
            SELECT tweet_id
            FROM posts
            WHERE tweet_id IS NOT NULL
        """

        rows = self.db.fetchall(query)

        for row in rows:

            self.update_post_metrics(row["tweet_id"])