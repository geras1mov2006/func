from functools import cache, partial


def need(compute):
    return cache(compute)


def filter_by(key):
    return lambda value: lambda items: list(
        filter(lambda item: key() in item and item[key()] == value(), items())
    )


def apply_filter(key, value, items):
    return filter_by(key)(value)(items)


def filter_by_category(value, items):
    return partial(apply_filter, need(lambda: "category"))(value, items)


def greater_than(threshold):
    return lambda number: number > threshold()


def select_above(*numbers, threshold):
    return list(
        filter(greater_than(threshold), map(lambda get_number: get_number(), numbers))
    )


def lazy(func):
    def add_argument(*args, **kwargs):
        return lazy(partial(func, *args, **kwargs))

    @cache
    def evaluate():
        return func()

    def step(*args, **kwargs):
        return {
            0: evaluate,
            1: add_argument,
        }[len(args) + len(kwargs)](*args, **kwargs)

    return step


def calculate_threshold():
    print("Вычисляем порог")
    return 10


def demonstrate(pending):
    print("Переданы числа 4 и 18. Запускаем отбор.")
    print(pending())

    print("Добавляем 7 и 25.")
    print(pending(need(lambda: 7))(need(lambda: 25))())


def main(products, numbers):
    print(filter_by(need(lambda: "name"))(need(lambda: "Chair"))(products))
    print(filter_by_category(need(lambda: "electronics"), products))
    print(list(filter(greater_than(need(lambda: 10)), numbers())))

    print("Пустой набор:", lazy(select_above)(threshold=need(lambda: 1 / 0))())

    demonstrate(
        lazy(select_above)
        (threshold=need(calculate_threshold))
        (need(lambda: 4))
        (need(lambda: 18))
    )


main(
    need(lambda: [
        {"name": "Keyboard", "category": "electronics"},
        {"name": "Chair", "category": "furniture"},
        {"name": "Mouse", "category": "electronics"},
    ]),
    need(lambda: [18, 4, 25, 10, 7]),
)
