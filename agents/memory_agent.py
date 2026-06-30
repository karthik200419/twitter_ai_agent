from services.memory_service import MemoryService

from logger import get_logger

logger = get_logger(__name__)


class MemoryAgent:

    def __init__(self):

        self.memory = MemoryService()

    def already_posted(self, topic):

        logger.info("Checking memory...")

        return self.memory.exists(topic)

    def remember(
        self,
        topic,
        tweet,
        hashtags,
        image,
        tweet_id=None
    ):

        logger.info("Saving memory...")

        self.memory.save(
            topic=topic,
            tweet=tweet,
            hashtags=hashtags,
            image=image,
            tweet_id=tweet_id
        )