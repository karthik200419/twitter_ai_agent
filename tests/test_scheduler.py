from unittest.mock import MagicMock

from scheduler import Scheduler


def test_post_job():

    scheduler = Scheduler()

    scheduler.orchestrator.run = MagicMock()

    scheduler.post_job()

    scheduler.orchestrator.run.assert_called_once()


def test_reply_job():

    scheduler = Scheduler()

    scheduler.reply_agent.process_mentions = MagicMock()

    scheduler.reply_job()

    scheduler.reply_agent.process_mentions.assert_called_once()


def test_analytics_job():

    scheduler = Scheduler()

    scheduler.analytics_agent.update = MagicMock()

    scheduler.analytics_job()

    scheduler.analytics_agent.update.assert_called_once()