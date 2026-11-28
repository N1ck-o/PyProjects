import re
from functools import reduce


pattern = re.compile(r'^(\S(?:.*\S)?)\s---\s(\d+)(?:,(\d{2}))?\s(?:руб|коп)\.$')


def converting_products(elem):
    product = elem.group(1)
    rub = int(elem.group(2))
    if elem.group(3):
        kop = int(elem.group(3))
    else:
        kop = 0
    return product, rub * 100 + kop


def find_expensive(elem):
    expensive_list = [(name, price) for name, price in elem if price >= 100000]
    expensive_list.sort(key=lambda x: (-x[1], x[0]))
    return expensive_list


def add_price(total, item):
    name, price = item
    return total + price


def print_solve(products, expensive, n):
    for name, price in expensive:
        print(f"{name}: {price / 100:.2f}")
    price_all = reduce(add_price, items, 0)
    print(f"Итого: {price_all / 100:.2f}")
    print(f"Некорректных строк: {n-len(products)}")


while True:
    try:
        n = int(input('Введите количество строк: '))
    except ValueError:
        exit('Некорректное значение.')
    lines = [input() for _ in range(n)]
    correct_str = list(filter(None, map(pattern.match, lines)))
    items = list(map(converting_products, correct_str))
    print_solve(items, find_expensive(items), n)
    while True:
        print('Ещё раз? (y,n)')
        choise = input().strip().lower()
        if choise == 'y':
            break
        if choise == 'n':
            exit()
