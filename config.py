import os

from dotenv import load_dotenv

load_dotenv()


class Config:

    # ==================================================
    # OpenAI
    # ==================================================

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    # ==================================================
    # Twitter / X
    # ==================================================

    TWITTER_API_KEY = os.getenv("TWITTER_API_KEY")
    TWITTER_API_SECRET = os.getenv("TWITTER_API_SECRET")
    TWITTER_ACCESS_TOKEN = os.getenv("TWITTER_ACCESS_TOKEN")
    TWITTER_ACCESS_SECRET = os.getenv("TWITTER_ACCESS_SECRET")
    TWITTER_BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")

    # ==================================================
    # Reddit
    # ==================================================

    REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
    REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
    REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT")

    # ==================================================
    # News API
    # ==================================================

    NEWS_API_KEY = os.getenv("NEWS_API_KEY")

    # ==================================================
    # Database
    # ==================================================

    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "twitter_agent.db"
    )

    # ==================================================
    # Logging
    # ==================================================

    LOG_LEVEL = os.getenv(
        "LOG_LEVEL",
        "INFO"
    )

    # ==================================================
    # Scheduler
    # ==================================================

    POST_INTERVAL_MINUTES = int(
        os.getenv(
            "POST_INTERVAL_MINUTES",
            60
        )
    )

    REPLY_CHECK_INTERVAL = int(
        os.getenv(
            "REPLY_CHECK_INTERVAL",
            10
        )
    )

    ANALYTICS_INTERVAL = int(
        os.getenv(
            "ANALYTICS_INTERVAL",
            30
        )
    )

    # ==================================================
    # Tweet Configuration
    # ==================================================

    MAX_TWEET_LENGTH = int(
        os.getenv(
            "MAX_TWEET_LENGTH",
            280
        )
    )

    MAX_HASHTAGS = int(
        os.getenv(
            "MAX_HASHTAGS",
            4
        )
    )

    # ==================================================
    # Image Generation
    # ==================================================

    IMAGE_OUTPUT_DIR = os.getenv(
        "IMAGE_OUTPUT_DIR",
        "data/images"
    )

    # ==================================================
    # Dashboard
    # ==================================================

    DASHBOARD_HOST = os.getenv(
        "DASHBOARD_HOST",
        "127.0.0.1"
    )

    DASHBOARD_PORT = int(
        os.getenv(
            "DASHBOARD_PORT",
            5000
        )
    )

    DEBUG = os.getenv(
        "DEBUG",
        "False"
    ).lower() == "true"

    # ==================================================
    # Validation
    # ==================================================

    @classmethod
    def validate(cls):

        required = {

            "OPENAI_API_KEY": cls.OPENAI_API_KEY,

            "TWITTER_API_KEY": cls.TWITTER_API_KEY,

            "TWITTER_API_SECRET": cls.TWITTER_API_SECRET,

            "TWITTER_ACCESS_TOKEN": cls.TWITTER_ACCESS_TOKEN,

            "TWITTER_ACCESS_SECRET": cls.TWITTER_ACCESS_SECRET,

            "TWITTER_BEARER_TOKEN": cls.TWITTER_BEARER_TOKEN,

            "NEWS_API_KEY": cls.NEWS_API_KEY,

            "REDDIT_CLIENT_ID": cls.REDDIT_CLIENT_ID,

            "REDDIT_CLIENT_SECRET": cls.REDDIT_CLIENT_SECRET,

            "REDDIT_USER_AGENT": cls.REDDIT_USER_AGENT

        }

        missing = []

        for key, value in required.items():

            if not value:

                missing.append(key)

        if missing:

            raise ValueError(

                "Missing environment variables:\n\n"

                + "\n".join(missing)

            )

        return True