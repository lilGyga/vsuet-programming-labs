from logic import (
    add_record,
    delete_record,
    find_records,
    set_completed,
    statistics,
    validate_records,
)

empty_stats = statistics([])
assert empty_stats == {
    "total_count": 0,
    "completed_count": 0,
    "uncompleted_count": 0,
    "total_amount": 0,
    "by_category": {},
}

records = []
r1 = add_record(records, "  Подтягивания  ", " воркаут ", 40)
r2 = add_record(records, "Подтягивания", "воркаут", 20)
r3 = add_record(records, "Бег на 5 км", "кардио", 30)

assert r1["id"] == 1 and r1["title"] == "Подтягивания" and r1["category"] == "воркаут"
assert r2["id"] == 2
assert r3["id"] == 3
assert r1["completed"] is False

assert set_completed(records, 2, True) is True
assert set_completed(records, 99, True) is False
assert records[1]["completed"] is True

found = find_records(records, "ПОДТЯГ")
assert [item["id"] for item in found] == [1, 2]
assert find_records(records, "плавание") == []

stats = statistics(records)
assert stats == {
    "total_count": 3,
    "completed_count": 1,
    "uncompleted_count": 2,
    "total_amount": 90,
    "by_category": {"воркаут": 60, "кардио": 30},
}

assert delete_record(records, 1) is True
assert delete_record(records, 1) is False
assert [item["id"] for item in records] == [2, 3]

r4 = add_record(records, "Жим лёжа", "зал", 50)
assert r4["id"] == 4

invalid_cases = [
    {"id": 1},
    [{"id": True, "title": "A", "category": "B", "amount": 10, "completed": False}],
    [{"id": 1, "title": "A", "category": "B", "amount": True, "completed": False}],
    [{"id": 1, "title": "A", "category": "B", "amount": -1, "completed": False}],
    [{"id": 1, "title": "   ", "category": "B", "amount": 10, "completed": False}],
    [{"id": 1, "title": "A", "category": "B", "amount": 10, "completed": "false"}],
    [
        {"id": 1, "title": "A", "category": "B", "amount": 10, "completed": False},
        {"id": 1, "title": "C", "category": "B", "amount": 20, "completed": True},
    ],
]

for bad in invalid_cases:
    try:
        validate_records(bad)
    except ValueError:
        pass
    else:
        assert False, f"Ошибка не обнаружена для: {bad}"

print("----------")
print("Все тесты logic.py пройдены!")
print("----------")
