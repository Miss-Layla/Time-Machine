from billboard import billboard_100
from spoty import *
import logging


LOGGER_NAME = "spoty"


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%m/%d/%Y %I:%M:%S %p",
    )





if __name__ == "__main__":
    setup_logging()

    sp = get_token()

    if sp:
        results = billboard_100()
        search_songs_and_create_playlist(sp, results, date="TimeMachine")


