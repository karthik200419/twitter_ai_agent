from services.twitter_service import TwitterService
from services.openai_service import OpenAIService
from services.memory_service import MemoryService

from logger import get_logger

logger = get_logger(__name__)


class ReplyAgent:

    def __init__(self):

        self.twitter = TwitterService()

        self.openai = OpenAIService()

        self.memory = MemoryService()

    def process_mentions(self):

        logger.info("Checking mentions...")

        mentions = self.twitter.get_mentions()

        if not mentions:
            return

        for mention in mentions:

            mention_id = mention["id"]

            if self.memory.reply_exists(mention_id):
                continue

            reply = self.generate_reply(
                mention["text"]
            )

            self.twitter.reply_to_tweet(

                mention_id,

                reply

            )

            self.memory.save_reply(

                mention_id,

                mention["text"],

                reply

            )

            logger.info(f"Replied to {mention_id}")

    def generate_reply(self, text):

        prompt = f"""
You are an AI Twitter assistant.

Reply professionally.

Rules:

- Be friendly.
- Keep under 250 characters.
- Never use emojis unless necessary.
- Never argue.
- Give useful information.

Comment:

{text}
"""

        return self.openai.generate_text(prompt)