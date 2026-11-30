import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analysis import (
    completion_counts,
    leader_completed_tasks,
    select_tasks,
    top_users,
    validate_todos,
)

sample_todos = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]
saved_copy = [item.copy() for item in sample_todos]

validate_todos(sample_todos)
counts = completion_counts(sample_todos)
assert counts == {5: 2, 10: 2}
assert top_users(counts) == [5, 10]
leaders_tasks = leader_completed_tasks(sample_todos)
assert [t["id"] for t in leaders_tasks] == [1, 3, 4, 5]

assert completion_counts([]) == {}
assert top_users({}) == []
assert leader_completed_tasks([]) == []

only_false = [
    {"id": 1, "userId": 3, "title": "Задача 1", "completed": False},
    {"id": 2, "userId": 4, "title": "Задача 2", "completed": False},
]
assert completion_counts(only_false) == {3: 0, 4: 0}
assert top_users(completion_counts(only_false)) == []
assert leader_completed_tasks(only_false) == []

single_leader = [
    {"id": 1, "userId": 1, "title": "A", "completed": True},
    {"id": 2, "userId": 2, "title": "B", "completed": False},
]
assert top_users(completion_counts(single_leader)) == [1]

selected = select_tasks(sample_todos, 5, 2)
assert [t["id"] for t in selected] == [5]
assert select_tasks(sample_todos, 99, 0) == []
assert select_tasks(sample_todos, 5, 5) == []
assert [t["id"] for t in select_tasks(sample_todos, 5, 1)] == [2, 5]
assert sample_todos == saved_copy

invalid_cases = [
    {"id": 1, "userId": 5, "title": "Не список", "completed": True},
    [
        {"id": 1, "userId": 5, "title": "A", "completed": True},
        {"id": 1, "userId": 6, "title": "B", "completed": False},
    ],
    [{"id": 1, "title": "Нет userId", "completed": True}],
    [{"id": 1, "userId": 5, "title": "Строка вместо bool", "completed": "false"}],
    [{"id": True, "userId": 5, "title": "Bool вместо int", "completed": True}],
]

for bad_data in invalid_cases:
    try:
        validate_todos(bad_data)
    except ValueError:
        pass
    else:
        assert False, f"Ошибка не обнаружена для: {bad_data}"

with TemporaryDirectory() as directory:
    path = Path(directory) / "selected.json"
    with open(path, "w", encoding="utf-8") as file:
        json.dump(selected, file, ensure_ascii=False, indent=2)
    with open(path, "r", encoding="utf-8") as file:
        restored = json.load(file)
    assert restored == selected

print("----------")
print("Все проверки лабораторной работы 11 пройдены!")
print("----------")
