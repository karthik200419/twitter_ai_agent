from flask import Flask
from flask import render_template
from flask import jsonify
from flask import request
from flask_socketio import SocketIO

from services.database_service import DatabaseService

from agents.orchestrator import Orchestrator
from agents.analytics_agent import AnalyticsAgent
from agents.reply_agent import ReplyAgent

from logger import get_logger

logger = get_logger(__name__)

app = Flask(__name__)

database = DatabaseService()

orchestrator = Orchestrator()
analytics_agent = AnalyticsAgent()
reply_agent = ReplyAgent()
socketio = SocketIO(
    app,
    cors_allowed_origins="*",
    async_mode="eventlet"
)


@app.route("/")
def dashboard():

    logger.info("Loading dashboard...")

    stats = database.get_dashboard_stats()

    tweets = database.get_recent_tweets(
        limit=20
    )

    analytics = database.get_recent_analytics(
        limit=20
    )

    memory = database.get_recent_memory(
        limit=10
    )

    return render_template(

        "index.html",

        stats=stats,

        tweets=tweets,

        analytics=analytics,

        memory=memory

    )


@app.route("/api/analytics")
def analytics_api():

    analytics = database.get_recent_analytics(
        limit=20
    )

    data = []

    for row in analytics:

        data.append({

            "tweet_id": row[0],

            "likes": row[1],

            "replies": row[2],

            "reposts": row[3],

            "impressions": row[5]

        })

    return jsonify(data)


@app.route("/post", methods=["POST"])
def create_post():

    try:

        logger.info("Dashboard requested a new post.")

        result = orchestrator.run()
        socketio.emit(

            "refresh_dashboard",

            {

            "type": "tweet"

            }

        )

        return jsonify({

            "success": True,

            "message": "Tweet posted successfully.",

            "data": result

        })

    except Exception as e:

        logger.exception(e)

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


@app.route("/update-analytics", methods=["POST"])
def update_analytics():

    try:

        logger.info("Updating analytics...")

        analytics = analytics_agent.update()
        socketio.emit(

            "refresh_dashboard",

            {

            "type": "analytics"

            }

        )

        return jsonify({

            "success": True,

            "analytics": analytics

        })

    except Exception as e:

        logger.exception(e)

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


@app.route("/check-mentions", methods=["POST"])
def check_mentions():

    try:

        logger.info("Checking mentions...")

        replies = reply_agent.process_mentions()
        socketio.emit(

            "refresh_dashboard",

            {

            "type": "mentions"

            }

        )

        return jsonify({

            "success": True,

            "processed": len(replies),

            "replies": replies

        })

    except Exception as e:

        logger.exception(e)

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


if __name__ == "__main__":

    socketio.run(

        app,

        host="0.0.0.0",

        port=5000,

        debug=True

    )