import unittest

from services.database_service import DatabaseService


class TestDatabaseService(unittest.TestCase):

    def setUp(self):

        self.database = DatabaseService()

    def test_dashboard_stats(self):

        stats = self.database.get_dashboard_stats()

        self.assertIsNotNone(stats)

    def test_recent_tweets(self):

        tweets = self.database.get_recent_tweets(limit=5)

        self.assertIsInstance(tweets, list)

    def test_recent_memory(self):

        memory = self.database.get_recent_memory(limit=5)

        self.assertIsInstance(memory, list)