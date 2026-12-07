import logging
from random import randint

logging.basicConfig(level=logging.INFO,
                    format="%(levelname)s %(asctime)s || %(message)s",
                    datefmt="%H:%M:%S")

random_numbers = [randint(-100, 100) for i in range(10)]
for x in random_numbers:
    try:
        if 42 % x == 0:
            logging.info(
                f"42 делится на {x} без остатка с результатом: {42 / x}")
        else:
            logging.warning(
                f"42 делится на {x} с остатком с результатом: {42 / x}")
    except ZeroDivisionError:
        logging.error("Среди делителей встретился ноль")
