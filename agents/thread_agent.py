from services.openai_service import OpenAIService
from utils.prompt_loader import PromptLoader
from logger import get_logger

logger = get_logger(__name__)


class ThreadAgent:

    def __init__(self):
        self.ai = OpenAIService()

    def generate_thread(self, topic, research):

        prompt = PromptLoader.load("thread_prompt.txt")

        prompt = prompt.format(
            topic=topic,
            research=research
        )

        logger.info("Generating thread...")

        response = self.ai.generate(prompt)

        if not response:
            return []

        tweets = [
            tweet.strip()
            for tweet in response.split("===TWEET===")
            if tweet.strip()
        ]

        return tweets