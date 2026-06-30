from config import Config


def test_openai_key_exists():

    assert Config.OPENAI_API_KEY is not None


def test_twitter_key_exists():

    assert Config.TWITTER_API_KEY is not None


def test_news_key_exists():

    assert Config.NEWS_API_KEY is not None