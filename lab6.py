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
    return lambda order_id: next(
        filter(lambda order: order["id"] == order_id, orders),
        None
    )


P = find_in(ORDERS)


def increment(x):
    return x + 1


def double(x):
    return x * 2


def check_laws(box):
    print("Тождество:", box.map(lambda x: x) == box)

    print("Композиция:", box.map(increment).map(double) == box.map(
        lambda x: double(increment(x))
    ))


print("Суммы заказов:", order_totals(ORDERS))

print("Заказ 2:", P(2))
print("Заказ 99:", P(99))

print("Сумма заказа 2:", OptionalBox(P(2)).map(get_total))
print("Сумма заказа 99:", OptionalBox(P(99)).map(get_total))

check_laws(OptionalBox(10))
check_laws(OptionalBox(None))
19b6ea6dda1888b884b449d44c412a57d242751e753ce24e70f2529d92718885
