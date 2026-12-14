from functools import partial
from typing import Final


def filter_by(key):
    return lambda value: lambda items: list(
        filter(lambda item: key in item and item[key] == value, items)
    )


def apply_filter(key, value, items):
    return filter_by(key)(value)(items)


def filter_by_category(value):
    return partial(apply_filter, "category", value)


def greater_than(threshold):
    return lambda x: x > threshold


P: Final = greater_than(5)


def main(items, numbers):
    print(filter_by("name")("carrot")(items))
    print(filter_by_category("fruit")(items))

    print(P(8))
    print(P(3))
    print(list(filter(P, numbers)))


main(
    [
        {"name": "apple", "category": "fruit"},
        {"name": "carrot", "category": "vegetable"},
        {"name": "banana", "category": "fruit"},
    ],
    [1, 6, 8, 2, 9],
)
6a61fb3de46b100f5bd717c6565ea4ed768be5da2ece454005d20cdc4b803ce5
