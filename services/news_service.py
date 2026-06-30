import requests

from config import Config
from logger import get_logger

logger = get_logger(__name__)


class NewsService:

    BASE_URL = "https://newsapi.org/v2/everything"

    def search(self, query, page_size=5):

        params = {
            "q": query,
            "pageSize": page_size,
            "sortBy": "publishedAt",
            "apiKey": Config.NEWS_API_KEY
        }

        try:

            response = requests.get(self.BASE_URL, params=params)

            response.raise_for_status()

            data = response.json()

            articles = []

            for article in data.get("articles", []):

                articles.append({

                    "title": article["title"],
                    "description": article["description"],
                    "url": article["url"],
                    "source": article["source"]["name"]

                })

            return articles

        except Exception as e:

            logger.error(e)

            return []