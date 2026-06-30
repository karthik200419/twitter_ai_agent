from logger import get_logger
from services.openai_service import OpenAIService

logger = get_logger(__name__)


class HashtagAgent:

    def __init__(self):
        self.openai = OpenAIService()

    def generate_hashtags(self, tweet: str) -> list:
        """
        Generate relevant hashtags for a tweet.
        """

        prompt = f"""
You are a social media growth expert.

Generate ONLY 3 to 5 highly relevant hashtags.

Rules:

- Return hashtags only.
- No numbering.
- No explanations.
- One hashtag per line.
- Use a mix of:
    • Broad hashtags
    • Niche hashtags
- Avoid spammy hashtags.
- Avoid banned hashtags.
- Avoid hashtags longer than 25 characters.
- Avoid repeating the same word.
- Keep them highly relevant.

Tweet:

{tweet}
"""

        try:

            response = self.openai.generate_text(prompt)

            hashtags = []

            for line in response.split("\n"):

                tag = line.strip()

                if not tag:
                    continue

                if not tag.startswith("#"):
                    tag = "#" + tag

                hashtags.append(tag)

            # Remove duplicates while preserving order
            hashtags = list(dict.fromkeys(hashtags))

            return hashtags[:5]

        except Exception as e:

            logger.exception("Failed to generate hashtags")

            return []