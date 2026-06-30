import unittest

from services.twitter_service import TwitterService


class TestTwitterService(unittest.TestCase):

    def setUp(self):

        self.twitter = TwitterService()

    def test_service_created(self):

        self.assertIsNotNone(

            self.twitter

        )