# media_engine.py

STUDENT_ID = "TUPM-25-0844"
SEED_NUM = int(STUDENT_ID[-1])
FAVORITE_ARTIST = "THE RIDLEYS"

CONTROL_NUM = max(1, SEED_NUM)


def monitor(func):
    def wrapper(limit):
        print("Processing started")
        total, count = func(limit)
        print("Processing Completed")
        return total, count
    return wrapper


def play_count_stream(limit):
    """
    Generator that yields squared even numbers
    up to the limit.
    """
    for num in range(limit):
        if num % 2 == 0:
            yield num ** 2


@monitor
def run_stream(limit):
    total_plays = 0
    records = 0

    for play in play_count_stream(limit):
        total_plays += play
        records += 1

    return total_plays, records