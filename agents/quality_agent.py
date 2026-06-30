from services.openai_service import OpenAIService
from utils.prompt_loader import PromptLoader
from logger import get_logger

logger = get_logger(__name__)


class QualityAgent:

    def __init__(self):
        self.ai = OpenAIService()

    def review(self, tweet):

        prompt = PromptLoader.load("quality_prompt.txt")

        prompt = prompt.format(tweet=tweet)

        logger.info("Reviewing tweet quality...")

        return self.ai.generate(prompt)