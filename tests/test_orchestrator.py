from unittest.mock import MagicMock

from agents.orchestrator import Orchestrator


def test_run():

    orchestrator = Orchestrator()

    # Trend Agent
    orchestrator.get_topic = MagicMock(
        return_value="Artificial Intelligence"
    )

    # Memory
    orchestrator.memory.already_posted = MagicMock(
        return_value=False
    )

    orchestrator.memory.remember = MagicMock()

    # Research
    orchestrator.research_topic = MagicMock(
        return_value="Research about AI"
    )

    # Tweet Generation
    orchestrator.generate_tweet = MagicMock(
        return_value="AI is changing the future."
    )

    # Hashtags
    orchestrator.hashtag_agent.generate_hashtags = MagicMock(
        return_value=["#AI", "#MachineLearning"]
    )

    # Image
    orchestrator.generate_image = MagicMock(
        return_value="image.png"
    )

    # Database
    orchestrator.save_draft = MagicMock(
        return_value=1
    )

    # Twitter Publish
    orchestrator.publish = MagicMock(
        return_value={
            "id": "12345"
        }
    )

    # Run pipeline
    result = orchestrator.run()

    # Verify execution
    orchestrator.publish.assert_called_once()
    orchestrator.memory.remember.assert_called_once()

    # Verify returned value
    assert result is not None