import logging
import random


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s || %(message)s",
    datefmt="%H:%M:%S"
)


def divisions(numbers):
    for x in numbers:
        try:
            result = 42 / x
        except ZeroDivisionError:
            logging.error("Среди делителей встретился ноль")
        else:
            if 42 % x == 0:
                logging.info(f"42 делится на {x} без остатка с результатом: {result}")
            else:
                logging.warning(f"42 делится на {x} с остатком с результатом: {result:.2f}")


while True:
    numbers = [random.randint(-100, 100) for _ in range(10)]
    divisions(numbers)
    while True:
        print('Ещё раз? (y,n)')
        choise = input().strip().lower()
        if choise == 'y':
            break
        if choise == 'n':
            exit()
