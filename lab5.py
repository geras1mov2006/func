from functools import reduce


STUDENTS = [
    {"name": "Анна", "age": 20, "grade": 4.5},
    {"name": "Борис", "age": 22, "grade": 3.8},
    {"name": "Виктор", "age": 19, "grade": 4.2},
    {"name": "Галина", "age": 21, "grade": 4.9},
    {"name": "Дмитрий", "age": 23, "grade": 3.5},
]


def l1(students):
    return list(map(
        lambda student: f"Имя: {student['name']}, Оценка: {student['grade']}",
        students
    ))

def l2(field):
    return lambda threshold: lambda students: filter(
        lambda student: student[field] > threshold,
        students
    )


def l3(sortedstudents):
    return (
        reduce(lambda x, y: x + y["age"], sortedstudents, 0)
        / len(sortedstudents) if sortedstudents else None
    )

P = l2("grade")(4.0)


print(l1(STUDENTS))
print()
print(*P(STUDENTS))
print()
print(l3(list(P(STUDENTS))))
0c3d2e408296126205304185026234bc3cec498cd05b4bf98339b53a404c481d
