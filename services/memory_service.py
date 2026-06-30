from database import Database

from logger import get_logger

logger = get_logger(__name__)


class MemoryService:

    def __init__(self):

        self.db = Database()

    def exists(self, topic):
        """
        Check whether a topic has already been posted.
        """

        try:

            query = """
                SELECT id
                FROM posts
                WHERE LOWER(topic) = LOWER(?)
                LIMIT 1
            """

            result = self.db.fetchone(
                query,
                (topic,)
            )

            return result is not None

        except Exception:

            logger.exception("Failed to check memory.")

            return False

    def save(
        self,
        topic,
        tweet,
        hashtags,
        image,
        tweet_id=None
    ):
        """
        Save a successfully published post.
        """

        try:

            if isinstance(hashtags, list):
                hashtags = ",".join(hashtags)

            query = """
                INSERT INTO posts
                (
                    topic,
                    tweet,
                    hashtags,
                    image,
                    tweet_id
                )
                VALUES (?, ?, ?, ?, ?)
            """

            self.db.execute(
                query,
                (
                    topic,
                    tweet,
                    hashtags,
                    image,
                    tweet_id
                )
            )

            logger.info("Memory saved.")

        except Exception:

            logger.exception("Failed to save memory.")

    def get_recent_posts(self, limit=20):
        """
        Return the most recent posts.
        """

        try:

            query = """
                SELECT *
                FROM posts
                ORDER BY id DESC
                LIMIT ?
            """

            return self.db.fetchall(
                query,
                (limit,)
            )

        except Exception:

            logger.exception("Failed to fetch recent posts.")

            return []
    def reply_exists(self, mention_id):

        query = """

        SELECT id

        FROM replies

        WHERE mention_id=?

        LIMIT 1

        """

        row = self.db.fetchone(

        query,

        (mention_id,)

        )

        return row is not None    
    
    def save_reply(

        self,

        mention_id,

        comment,

        reply

    ):

        query = """

        INSERT INTO replies(

        mention_id,

        comment,

        reply

        )

        VALUES(?,?,?)

        """

        self.db.execute(

        query,

            (

                mention_id,

                comment,

                reply

        )

        )