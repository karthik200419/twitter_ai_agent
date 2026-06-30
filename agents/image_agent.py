from services.openai_service import OpenAIService
from services.image_service import ImageService

from utils.prompt_loader import PromptLoader
from logger import get_logger

logger = get_logger(__name__)


class ImageAgent:

    def __init__(self):

        self.ai = OpenAIService()
        self.image_service = ImageService()

    def generate_image(self, tweet):

        prompt = PromptLoader.load(
            "image_prompt.txt"
        )

        prompt = prompt.format(
            tweet=tweet
        )

        logger.info("Generating image prompt...")

        image_prompt = self.ai.generate(prompt)

        image_path = self.image_service.generate_image(
            image_prompt
        )

        return image_path