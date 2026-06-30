import tweepy

from config import Config
from logger import get_logger

logger = get_logger(__name__)


class TwitterService:

    def __init__(self):

        self.client = tweepy.Client(
            consumer_key=Config.TWITTER_API_KEY,
            consumer_secret=Config.TWITTER_API_SECRET,
            access_token=Config.TWITTER_ACCESS_TOKEN,
            access_token_secret=Config.TWITTER_ACCESS_SECRET,
            bearer_token=Config.TWITTER_BEARER_TOKEN,
            wait_on_rate_limit=True
        )

        self.user_id = None

    # --------------------------------------------------
    # Validate Tweet
    # --------------------------------------------------

    def validate_tweet(self, text):

        if not text:
            return False

        if len(text) > 280:
            return False

        return True

    # --------------------------------------------------
    # Create Tweet
    # --------------------------------------------------

    def post_tweet(
        self,
        text,
        image_path=None
    ):

        try:

            if not self.validate_tweet(text):

                logger.error("Invalid tweet.")

                return None

            # Image upload will be added later
            # image_path is reserved for future use.

            response = self.client.create_tweet(
                text=text
            )

            logger.info("Tweet posted successfully.")

            return response.data

        except Exception as e:

            logger.exception(e)

            return None

    # --------------------------------------------------
    # Delete Tweet
    # --------------------------------------------------

    def delete_tweet(self, tweet_id):

        try:

            self.client.delete_tweet(tweet_id)

            logger.info("Tweet deleted.")

            return True

        except Exception as e:

            logger.exception(e)

            return False

    # --------------------------------------------------
    # Get Tweet
    # --------------------------------------------------

    def get_tweet(self, tweet_id):

        try:

            return self.client.get_tweet(
                tweet_id,
                tweet_fields=[
                    "created_at",
                    "public_metrics"
                ]
            )

        except Exception as e:

            logger.exception(e)

            return None

    # --------------------------------------------------
    # Get Tweet Metrics
    # --------------------------------------------------

    def get_tweet_metrics(self, tweet_id):

        try:

            response = self.client.get_tweet(
                tweet_id,
                tweet_fields=[
                    "public_metrics"
                ]
            )

            if response.data is None:
                return None

            metrics = response.data.public_metrics

            return {

                "likes": metrics.get(
                    "like_count",
                    0
                ),

                "replies": metrics.get(
                    "reply_count",
                    0
                ),

                "reposts": metrics.get(
                    "retweet_count",
                    0
                ),

                "quotes": metrics.get(
                    "quote_count",
                    0
                ),

                # Not available from this endpoint
                "bookmarks": 0,

                # Requires higher API access
                "impressions": 0

            }

        except Exception as e:

            logger.exception(e)

            return None

    # --------------------------------------------------
    # Search Recent Tweets
    # --------------------------------------------------

    def search_recent(
        self,
        query,
        max_results=10
    ):

        try:

            return self.client.search_recent_tweets(
                query=query,
                max_results=max_results
            )

        except Exception as e:

            logger.exception(e)

            return None

    # --------------------------------------------------
    # Get Logged-in User
    # --------------------------------------------------

    def get_me(self):

        try:

            response = self.client.get_me()

            if response.data:

                self.user_id = response.data.id

            return response

        except Exception as e:

            logger.exception(e)

            return None

    # --------------------------------------------------
    # Get Mentions
    # --------------------------------------------------

    def get_mentions(
        self,
        max_results=10
    ):

        try:

            if self.user_id is None:

                self.get_me()

            if self.user_id is None:

                return []

            return self.client.get_users_mentions(
                id=self.user_id,
                max_results=max_results
            )

        except Exception as e:

            logger.exception(e)

            return []

    # --------------------------------------------------
    # Reply To Tweet
    # --------------------------------------------------

    def reply_to_tweet(
        self,
        tweet_id,
        text
    ):

        try:

            if not self.validate_tweet(text):

                logger.error("Invalid reply.")

                return None

            response = self.client.create_tweet(
                text=text,
                in_reply_to_tweet_id=tweet_id
            )

            logger.info("Reply posted.")

            return response.data

        except Exception as e:

            logger.exception(e)

            return None

    # --------------------------------------------------
    # Post Thread
    # --------------------------------------------------

    def post_thread(self, tweets):

        previous_tweet_id = None

        posted = []

        for tweet in tweets:

            try:

                if not self.validate_tweet(tweet):

                    logger.warning(
                        "Skipping invalid tweet in thread."
                    )

                    continue

                if previous_tweet_id:

                    response = self.client.create_tweet(
                        text=tweet,
                        in_reply_to_tweet_id=previous_tweet_id
                    )

                else:

                    response = self.client.create_tweet(
                        text=tweet
                    )

                previous_tweet_id = response.data["id"]

                posted.append(response.data)

            except Exception as e:

                logger.exception(e)

                break

        logger.info(
            f"Thread posted ({len(posted)} tweets)."
        )

        return posted