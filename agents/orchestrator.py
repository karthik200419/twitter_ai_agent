from agents.trend_agent import TrendAgent
from agents.research_agent import ResearchAgent
from agents.tweet_agent import TweetAgent
from agents.quality_agent import QualityAgent
from agents.image_agent import ImageAgent
from agents.hashtag_agent import HashtagAgent
from agents.memory_agent import MemoryAgent

from services.twitter_service import TwitterService
from services.database_service import DatabaseService

from logger import get_logger

logger = get_logger(__name__)


class Orchestrator:

    def __init__(self):

        self.trend_agent = TrendAgent()
        self.memory = MemoryAgent()
        self.hashtag_agent = HashtagAgent()
        self.research_agent = ResearchAgent()
        self.tweet_agent = TweetAgent()
        self.quality_agent = QualityAgent()
        self.image_agent = ImageAgent()

        self.twitter_service = TwitterService()
        self.database = DatabaseService()

    # -------------------------------
    # Get Trending Topic
    # -------------------------------

    def get_topic(self):

        logger.info("Fetching trends...")

        trends = self.trend_agent.get_trends()

        if not trends:

            logger.warning("No trends found.")

            return None

        topic = trends[0]["topic"]

        logger.info(f"Selected Topic: {topic}")

        return topic

    # -------------------------------
    # Research Topic
    # -------------------------------

    def research_topic(self, topic):

        logger.info("Researching topic...")

        research = self.research_agent.research(topic)

        articles = research.get("articles", [])

        research_text = ""

        for article in articles:

            research_text += article.get("title", "") + "\n"

            if article.get("description"):

                research_text += (
                    article["description"] +
                    "\n\n"
                )

        return research_text

    # -------------------------------
    # Generate Tweet
    # -------------------------------

    def generate_tweet(self, topic, research):

        logger.info("Generating tweet...")

        draft = self.tweet_agent.generate_tweet(
            topic,
            research
        )

        logger.info("Improving tweet quality...")

        final_tweet = self.quality_agent.review(
            draft
        )

        return final_tweet

    # -------------------------------
    # Generate Image
    # -------------------------------

    def generate_image(self, tweet):

        logger.info("Generating image...")

        return self.image_agent.generate_image(
            tweet
        )

    # -------------------------------
    # Save Draft
    # -------------------------------

    def save_draft(
        self,
        topic,
        tweet,
        image_path
    ):

        logger.info("Saving draft...")

        return self.database.save_generated_tweet(
            topic,
            tweet,
            image_path
        )

    # -------------------------------
    # Publish Tweet
    # -------------------------------

    def publish(
        self,
        tweet_id,
        tweet,
        image_path=None
    ):

        choice = input(
            "\nPost this tweet? (y/n): "
        )

        if choice.lower() != "y":

            logger.info("Posting cancelled.")

            return None

        response = self.twitter_service.post_tweet(
            tweet,
            image_path
        )

        if response:

            self.database.mark_posted(
                tweet_id,
                response["id"]
            )

            logger.info(
                "Tweet posted successfully."
            )

            return response

        logger.error("Tweet posting failed.")

        return None

    # -------------------------------
    # Main Workflow
    # -------------------------------

    def run(self):

        logger.info("=" * 60)
        logger.info("Starting Twitter AI Agent")
        logger.info("=" * 60)

        # ---------------------------------
        # Step 1 : Get Topic
        # ---------------------------------

        topic = self.get_topic()

        if topic is None:

            return

        # ---------------------------------
        # Step 2 : Duplicate Check
        # ---------------------------------

        if self.memory.already_posted(topic):

            logger.info(
                "Topic already posted."
            )

            return

        # ---------------------------------
        # Step 3 : Research
        # ---------------------------------

        research = self.research_topic(
            topic
        )

        # ---------------------------------
        # Step 4 : Generate Tweet
        # ---------------------------------

        final_tweet = self.generate_tweet(
            topic,
            research
        )

        # ---------------------------------
        # Step 5 : Generate Hashtags
        # ---------------------------------

        hashtags = self.hashtag_agent.generate_hashtags(
            topic,
            final_tweet
        )

        if hashtags:

            final_tweet += (
                "\n\n" +
                " ".join(hashtags[:4])
            )

        # ---------------------------------
        # Step 6 : Generate Image
        # ---------------------------------

        image_path = self.generate_image(
            final_tweet
        )

        # ---------------------------------
        # Step 7 : Save Draft
        # ---------------------------------

        tweet_id = self.save_draft(
            topic,
            final_tweet,
            image_path
        )

        # ---------------------------------
        # Preview
        # ---------------------------------

        print("\n" + "=" * 60)
        print("FINAL TWEET")
        print("=" * 60)
        print(final_tweet)

        print("\n" + "=" * 60)
        print("IMAGE")
        print("=" * 60)
        print(image_path)

        # ---------------------------------
        # Step 8 : Publish
        # ---------------------------------

        response = self.publish(
            tweet_id,
            final_tweet,
            image_path
        )

        if response is None:

            return

        # ---------------------------------
        # Step 9 : Save Memory
        # ---------------------------------

        self.memory.remember(

            topic,

            final_tweet,

            hashtags,

            image_path,

            response["id"]

        )

        logger.info("=" * 60)
        logger.info("Workflow Completed Successfully")
        logger.info("=" * 60)