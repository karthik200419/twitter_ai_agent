from config import Config

from scheduler import Scheduler

from logger import get_logger

logger = get_logger(__name__)


def main():

    logger.info("=" * 60)
    logger.info("Starting Twitter AI Agent")
    logger.info("=" * 60)

    try:

        Config.validate()

        scheduler = Scheduler()

        scheduler.start()

    except KeyboardInterrupt:

        logger.info("Application stopped by user.")

    except Exception as e:

        logger.exception(e)


if __name__ == "__main__":

    main()