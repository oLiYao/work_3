"""
14 exercises: functions as first-class values in Python.
Run: python functions_first_class_tasks.py
"""

print("=== Завдання 1 — Функція як значення ===")
def square(x):
    return x * x

f = square
print(f(5))  # 25
print()


print("=== Завдання 2 — Список функцій ===")
def add_one(x):
    return x + 1


def double(x):
    return x * 2


def square2(x):
    return x * x


operations = [add_one, double, square2]
result = [func(10) for func in operations]
print(result)  # [11, 20, 100]
print()


print("=== Завдання 3 — Універсальна функція ===")
def apply(func, x):
    return func(x)


print(apply(square, 5))   # 25
print(apply(double, 5))   # 10
print()


print("=== Завдання 4 — Калькулятор ===")
def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def calculate(operation, a, b):
    return operation(a, b)


print(calculate(add, 2, 3))  # 5
print(calculate(mul, 2, 3))  # 6
print()


print("=== Завдання 5 — map_custom ===")
def map_custom(func, data):
    return [func(x) for x in data]


print(map_custom(lambda x: x * x, [1, 2, 3]))  # [1, 4, 9]
print()


print("=== Завдання 6 — Генератор функцій ===")
def multiplier(n):
    def inner(x):
        return x * n
    return inner


times3 = multiplier(3)
print(times3(5))  # 15
print()


print("=== Завдання 7 — Closure ===")
def make_adder(n):
    def inner(x):
        return x + n
    return inner


add10 = make_adder(10)
print(add10(5))  # 15
print()


print("=== Завдання 8 — Таблиця операцій ===")
operations_table = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}
print(operations_table["+"](2, 3))  # 5
print()


print("=== Завдання 9 — Динамічний вибір ===")
def sort_asc(data):
    return sorted(data)


def sort_desc(data):
    return sorted(data, reverse=True)


strategies = {
    "asc": sort_asc,
    "desc": sort_desc,
}
print(strategies["desc"]([1, 3, 2]))  # [3, 2, 1]
print()


print("=== Завдання 10 — Pipeline ===")
def pipeline(data, steps):
    for step in steps:
        data = step(data)
    return data


pipeline_result = pipeline(
    [1, 2, 3, 4],
    [
        lambda x: [i for i in x if i % 2 == 0],
        lambda x: [i * i for i in x],
    ],
)
print(pipeline_result)  # [4, 16]
print()


print("=== Завдання 11 — Обробка даних ===")
def process(data, func):
    return [func(x) for x in data]


numbers = [1, 2, 3, 4, 5]
print(process(numbers, lambda x: x * 2))  # [2, 4, 6, 8, 10]
print()


print("=== Завдання 12 — Транзакції ===")
def apply_tax(amount):
    return amount * 1.2


def apply_discount(amount):
    return amount * 0.9


def process_transactions(data, func):
    return [func(x) for x in data]


transactions = [100, 200, 300]
print(process_transactions(transactions, apply_tax))
print(process_transactions(transactions, apply_discount))
print()


print("=== Завдання 13 — Rule Engine ===")
rules = [
    lambda x: x + 10,
    lambda x: x * 2,
    lambda x: x - 5,
]


def apply_rules(value, rules_list):
    for rule in rules_list:
        value = rule(value)
    return value


print(apply_rules(5, rules))  # ((5+10)*2)-5 = 25
print()


print("=== Завдання 14 — Functional Engine ===")
engine = {
    "add": lambda a, b: a + b,
    "mul": lambda a, b: a * b,
    "square": lambda x: x * x,
}

print(engine["add"](2, 3))       # 5
print(engine["mul"](2, 3))       # 6
print(engine["square"](4))       # 16
