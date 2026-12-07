from functools import cache, partial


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


def collect_args(function):
    def add_argument(*args, **kwargs):
        return collect_args(partial(function, *args, **kwargs))

    def step(*args, **kwargs):
        return {
            0: function,
            1: add_argument,
        }[len(args) + len(kwargs)](*args, **kwargs)

    return step


def select_later(recipe):
    def with_threshold(get_threshold):
        @cache
        def get_predicate():
            return recipe(get_threshold())

        def with_numbers(get_numbers):
            def run(*args, **kwargs):
                return filter(
                    lambda x: get_predicate()(x),
                    get_numbers(*args, **kwargs),
                )

            return collect_args(run)

        return with_numbers

    return with_threshold


def numbers_between(start, stop):
    return range(start, stop)


def show_first(recipe):
    print(next(recipe(), None))


def main(items):
    print(filter_by("name")("carrot")(items))
    print(filter_by_category("fruit")(items))
    show_first(
        select_later(greater_than)(lambda: 5)(numbers_between)(1)(stop=10)
    )


main(
    [
        {"name": "apple", "category": "fruit"},
        {"name": "carrot", "category": "vegetable"},
        {"name": "banana", "category": "fruit"},
    ]
)
