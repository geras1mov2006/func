from dataclasses import dataclass


ORDERS = [
    {"id": 1, "total": 1500, "status": "new"},
    {"id": 2, "total": 3200, "status": "paid"},
    {"id": 3, "total": 0, "status": "cancelled"},
]


def get_total(order):
    return order["total"]


def order_totals(orders):
    return list(map(get_total, orders))


@dataclass(frozen=True)
class OptionalBox:
    value: object = None

    def map(self, function):
        return self if self.value is None else OptionalBox(function(self.value))


def find_in(orders):
    def search(order_id):
        return next(
            filter(lambda order: order["id"] == order_id, orders),
            None,
        )

    return lambda order_id: OptionalBox(order_id).map(search)


lookup = find_in(ORDERS)


def find_by_id(order_id):
    return lookup(order_id).value


def total_by_id(order_id):
    return lookup(order_id).map(get_total).value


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
