from services.memory_service import MemoryService


def test_save_memory():

    memory = MemoryService()

    memory.save(

        topic="Artificial Intelligence",

        tweet="AI is changing the world.",

        hashtags="#AI,#ML",

        image_path="image.png",

        twitter_post_id="123456"

    )

    assert memory.exists(
        "Artificial Intelligence"
    )


def test_duplicate_memory():

    memory = MemoryService()

    topic = "Python"

    memory.save(

        topic,

        "Python is awesome.",

        "#python",

        "",

        "111"

    )

    assert memory.exists(topic) is True