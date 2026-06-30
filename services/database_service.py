from database import Database


class DatabaseService:

    def __init__(self):

        self.db = Database()

    # ---------------------------------------
    # Tweet Operations
    # ---------------------------------------

    def save_generated_tweet(
        self,
        topic,
        tweet,
        image=""
    ):

        return self.db.save_tweet(
            topic,
            tweet,
            image
        )

    def mark_posted(
        self,
        tweet_id,
        twitter_post_id
    ):

        self.db.update_post(
            tweet_id,
            twitter_post_id
        )

    # ---------------------------------------
    # Dashboard
    # ---------------------------------------

    def get_dashboard_stats(self):

        conn = self.db.connect()

        cursor = conn.cursor()

        stats = {}

        cursor.execute("""

            SELECT COUNT(*)

            FROM tweets

        """)

        stats["total_tweets"] = cursor.fetchone()[0]

        cursor.execute("""

            SELECT COUNT(*)

            FROM tweets

            WHERE status='Posted'

        """)

        stats["posted_tweets"] = cursor.fetchone()[0]

        cursor.execute("""

            SELECT COUNT(*)

            FROM memory

        """)

        stats["memory_topics"] = cursor.fetchone()[0]

        cursor.execute("""

            SELECT

                IFNULL(SUM(likes),0),

                IFNULL(SUM(replies),0),

                IFNULL(SUM(reposts),0),

                IFNULL(SUM(impressions),0)

            FROM analytics

        """)

        row = cursor.fetchone()

        stats["likes"] = row[0]
        stats["replies"] = row[1]
        stats["reposts"] = row[2]
        stats["impressions"] = row[3]

        conn.close()

        return stats

    # ---------------------------------------
    # Recent Tweets
    # ---------------------------------------

    def get_recent_tweets(
        self,
        limit=10
    ):

        conn = self.db.connect()

        cursor = conn.cursor()

        cursor.execute("""

            SELECT

                id,
                topic,
                content,
                status,
                created_at

            FROM tweets

            ORDER BY created_at DESC

            LIMIT ?

        """, (limit,))

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ---------------------------------------
    # Recent Analytics
    # ---------------------------------------

    def get_recent_analytics(
        self,
        limit=10
    ):

        conn = self.db.connect()

        cursor = conn.cursor()

        cursor.execute("""

            SELECT

                tweet_id,
                likes,
                replies,
                reposts,
                quotes,
                impressions,
                engagement_rate

            FROM analytics

            ORDER BY updated_at DESC

            LIMIT ?

        """, (limit,))

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ---------------------------------------
    # Memory
    # ---------------------------------------

    def get_recent_memory(
        self,
        limit=10
    ):

        conn = self.db.connect()

        cursor = conn.cursor()

        cursor.execute("""

            SELECT

                topic,
                created_at

            FROM memory

            ORDER BY created_at DESC

            LIMIT ?

        """, (limit,))

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ---------------------------------------
    # Analytics
    # ---------------------------------------

    def save_analytics(
        self,
        tweet_id,
        likes,
        replies,
        reposts,
        quotes,
        bookmarks,
        impressions,
        engagement_rate
    ):

        self.db.save_analytics(
            tweet_id,
            likes,
            replies,
            reposts,
            quotes,
            bookmarks,
            impressions,
            engagement_rate
        )

    # ---------------------------------------
    # Memory
    # ---------------------------------------

    def topic_exists(
        self,
        topic
    ):

        return self.db.topic_exists(
            topic
        )

    def save_memory(
        self,
        topic,
        tweet,
        hashtags,
        image_path,
        twitter_post_id=None
    ):

        self.db.save_memory(
            topic,
            tweet,
            hashtags,
            image_path,
            twitter_post_id
        )