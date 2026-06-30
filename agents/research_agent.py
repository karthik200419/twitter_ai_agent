from services.news_service import NewsService

from logger import get_logger

logger = get_logger(__name__)


class ResearchAgent:

    def __init__(self):

        self.news = NewsService()

    def research(self, topic):

        logger.info(f"Researching: {topic}")

        articles = self.news.search(topic)

        result = {

            "topic": topic,
            "articles": articles

        }

        return result