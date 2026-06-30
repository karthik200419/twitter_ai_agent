from services.openai_service import OpenAIService
from utils.prompt_loader import PromptLoader
from logger import get_logger

logger = get_logger(__name__)


class TweetAgent:

    def __init__(self):

        self.ai = OpenAIService()

    def generate_tweet(self, topic, research):

        prompt = PromptLoader.load("tweet_prompt.txt")

        prompt = prompt.format(
            topic=topic,
            research=research
        )

        logger.info("Generating Tweet")

        return self.ai.generate(prompt)