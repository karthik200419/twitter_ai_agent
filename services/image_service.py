from openai import OpenAI

from config import Config
from logger import get_logger

import base64
import os


logger = get_logger(__name__)


class ImageService:

    def __init__(self):

        self.client = OpenAI(
            api_key=Config.OPENAI_API_KEY
        )

        os.makedirs("data/images", exist_ok=True)

    def generate_image(self, prompt, filename="generated_image.png"):

        try:

            result = self.client.images.generate(
                model="gpt-image-1",
                prompt=prompt,
                size="1024x1024"
            )

            image_bytes = base64.b64decode(result.data[0].b64_json)

            image_path = os.path.join(
                "data",
                "images",
                filename
            )

            with open(image_path, "wb") as f:
                f.write(image_bytes)

            logger.info(f"Image saved to {image_path}")

            return image_path

        except Exception as e:

            logger.error(e)

            return None