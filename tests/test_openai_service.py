import unittest

from services.openai_service import OpenAIService


class TestOpenAIService(unittest.TestCase):

    def setUp(self):

        self.ai = OpenAIService()

    def test_generate_exists(self):

        self.assertTrue(

            hasattr(

                self.ai,

                "generate"

            )

        )