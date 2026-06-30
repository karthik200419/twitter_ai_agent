import sqlite3

from logger import get_logger

logger = get_logger(__name__)


class Database:

    def __init__(self, db_name="twitter_agent.db"):

        self.db_name = db_name

        self.create_tables()

    def connect(self):

        conn = sqlite3.connect(self.db_name)

        conn.row_factory = sqlite3.Row

        return conn

    def create_tables(self):

        conn = self.connect()

        cursor = conn.cursor()

        # ==========================================
        # Tweets Table
        # ==========================================

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS tweets(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            topic TEXT NOT NULL,

            content TEXT NOT NULL,

            hashtags TEXT,

            image_path TEXT,

            twitter_post_id TEXT UNIQUE,

            status TEXT DEFAULT 'Draft',

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        # ==========================================
        # Memory Table
        # ==========================================

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS memory(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            topic TEXT UNIQUE,

            tweet TEXT,

            hashtags TEXT,

            image_path TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        # ==========================================
        # Analytics Table
        # ==========================================

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS analytics(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            tweet_id INTEGER UNIQUE,

            likes INTEGER DEFAULT 0,

            replies INTEGER DEFAULT 0,

            reposts INTEGER DEFAULT 0,

            quotes INTEGER DEFAULT 0,

            bookmarks INTEGER DEFAULT 0,

            impressions INTEGER DEFAULT 0,

            engagement_rate REAL DEFAULT 0,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(tweet_id) REFERENCES tweets(id)

        )
        """)
        
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS replies(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        mention_id TEXT UNIQUE,

        comment TEXT,

        reply TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        conn.commit()

        conn.close()

    # ==================================================
    # Generic Database Helpers
    # ==================================================

    def execute(self, query, params=()):

        conn = self.connect()

        cursor = conn.cursor()

        cursor.execute(query, params)

        conn.commit()

        conn.close()

    def fetchone(self, query, params=()):

        conn = self.connect()

        cursor = conn.cursor()

        cursor.execute(query, params)

        row = cursor.fetchone()

        conn.close()

        return row

    def fetchall(self, query, params=()):

        conn = self.connect()

        cursor = conn.cursor()

        cursor.execute(query, params)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ==================================================
    # Tweet Methods
    # ==================================================

    def save_tweet(

        self,

        topic,

        content,

        hashtags="",

        image_path="",

        status="Draft"

    ):

        conn = self.connect()

        cursor = conn.cursor()

        cursor.execute("""

            INSERT INTO tweets(

                topic,

                content,

                hashtags,

                image_path,

                status

            )

            VALUES(?,?,?,?,?)

        """, (

            topic,

            content,

            hashtags,

            image_path,

            status

        ))

        conn.commit()

        tweet_id = cursor.lastrowid

        conn.close()

        return tweet_id

    def update_post(

        self,

        tweet_id,

        twitter_post_id

    ):

        self.execute("""

            UPDATE tweets

            SET

                twitter_post_id=?,

                status='Posted'

            WHERE id=?

        """, (

            twitter_post_id,

            tweet_id

        ))

    # ==================================================
    # Memory Methods
    # ==================================================

    def topic_exists(self, topic):

        row = self.fetchone(

            """

            SELECT id

            FROM memory

            WHERE LOWER(topic)=LOWER(?)

            LIMIT 1

            """,

            (topic,)

        )

        return row is not None

    def save_memory(

        self,

        topic,

        tweet,

        hashtags,

        image_path

    ):

        if isinstance(hashtags, list):

            hashtags = ",".join(hashtags)

        self.execute("""

            INSERT OR IGNORE INTO memory(

                topic,

                tweet,

                hashtags,

                image_path

            )

            VALUES(?,?,?,?)

        """, (

            topic,

            tweet,

            hashtags,

            image_path

        ))

    # ==================================================
    # Analytics Methods
    # ==================================================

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

        self.execute("""

            INSERT OR REPLACE INTO analytics(

                tweet_id,

                likes,

                replies,

                reposts,

                quotes,

                bookmarks,

                impressions,

                engagement_rate

            )

            VALUES(?,?,?,?,?,?,?,?)

        """, (

            tweet_id,

            likes,

            replies,

            reposts,

            quotes,

            bookmarks,

            impressions,

            engagement_rate

        ))
    def get_mentions(self):

        return []    
    
    def reply_to_tweet(

        self,

        tweet_id,

        text

    ): 
        logger.info(

        f"Replying to {tweet_id}"

    )