from dataclasses import dataclass


ORDERS = [
    {"id": 1, "total": 1500, "status": "new"},
    {"id": 2, "total": 3200, "status": "paid"},
    {"id": 3, "total": 0, "status": "cancelled"},
]


# Уровень 1

def get_total(order):
    return order["total"]


def order_totals(orders):
    return list(map(get_total, orders))


# Уровень 2

@dataclass(frozen=True)
class OptionalBox:
    value: object = None

    def map(self, function):
        return self if self.value is None else type(self)(function(self.value))


# Уровень 3

class Maybe(OptionalBox):
    def bind(self, function):
        return self if self.value is None else function(self.value)


def find_in(orders):
    def search(order_id):
        return Maybe(next(
            filter(lambda order: order["id"] == order_id, orders),
            None,
        ))

    return lambda order_id: Maybe(order_id).bind(search)


find_maybe = find_in(ORDERS)


def find_by_id(order_id):
    return find_maybe(order_id).value


def total_by_id(order_id):
    return find_maybe(order_id).map(get_total).value


# Уровень 4

def increment(x):
    return x + 1


def double(x):
    return x * 2


def check_laws(box):
    print(box)
    print("Тождество:", box.map(lambda x: x) == box)
    print("Композиция:", box.map(increment).map(double) == box.map(
        lambda x: double(increment(x))
    ))


# Демонстрация

print("Суммы заказов:", order_totals(ORDERS))

print("map для 10:", OptionalBox(10).map(increment).value)
print("map для None:", OptionalBox(None).map(increment).value)

print("Заказ 2:", find_by_id(2))
print("Заказ 99:", find_by_id(99))

print("Сумма заказа 2:", total_by_id(2))
print("Сумма заказа 3:", total_by_id(3))
print("Сумма заказа 99:", total_by_id(99))

check_laws(OptionalBox(10))
check_laws(OptionalBox(0))
check_laws(OptionalBox(None))
