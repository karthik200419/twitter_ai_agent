from services.analytics_service import AnalyticsService

from logger import get_logger

logger = get_logger(__name__)


class AnalyticsAgent:

    def __init__(self):

        self.analytics = AnalyticsService()

    def update(self):

        logger.info("Updating tweet analytics...")

        self.analytics.update_all_posts()

    def get_best_posts(self, limit=10):

        return self.analytics.get_best_posts(limit)

    def get_best_topics(self, limit=10):

        return self.analytics.get_best_topics(limit)

    def get_best_hashtags(self, limit=10):

        return self.analytics.get_best_hashtags(limit)

    def get_best_posting_hours(self):

        return self.analytics.get_best_posting_hours()