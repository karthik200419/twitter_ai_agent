import time

import schedule

from logger import get_logger

from agents.orchestrator import Orchestrator
from agents.reply_agent import ReplyAgent
from agents.analytics_agent import AnalyticsAgent

logger = get_logger(__name__)


class Scheduler:

    def __init__(self):

        self.orchestrator = Orchestrator()

        self.reply_agent = ReplyAgent()

        self.analytics_agent = AnalyticsAgent()

    # -------------------------------------
    # Post Tweet
    # -------------------------------------

    def post_job(self):

        logger.info("=" * 60)
        logger.info("Running Tweet Job")
        logger.info("=" * 60)

        try:

            self.orchestrator.run()

        except Exception:

            logger.exception("Tweet job failed.")

    # -------------------------------------
    # Reply Job
    # -------------------------------------

    def reply_job(self):

        logger.info("=" * 60)
        logger.info("Running Reply Job")
        logger.info("=" * 60)

        try:

            self.reply_agent.process_mentions()

        except Exception:

            logger.exception("Reply job failed.")

    # -------------------------------------
    # Analytics Job
    # -------------------------------------

    def analytics_job(self):

        logger.info("=" * 60)
        logger.info("Running Analytics Job")
        logger.info("=" * 60)

        try:

            self.analytics_agent.update()

        except Exception:

            logger.exception("Analytics job failed.")

    # -------------------------------------
    # Register Jobs
    # -------------------------------------

    def register_jobs(self):

        # Every hour create a tweet

        schedule.every().hour.do(

            self.post_job

        )

        # Every 10 minutes check mentions

        schedule.every(10).minutes.do(

            self.reply_job

        )

        # Every 30 minutes update analytics

        schedule.every(30).minutes.do(

            self.analytics_job

        )

        logger.info("Scheduler started.")

    # -------------------------------------
    # Start Scheduler
    # -------------------------------------

    def start(self):

        self.register_jobs()

        while True:

            try:

                schedule.run_pending()

                time.sleep(5)

            except KeyboardInterrupt:

                logger.info("Scheduler stopped.")

                break

            except Exception:

                logger.exception(
                    "Scheduler crashed."
                )

                time.sleep(30)