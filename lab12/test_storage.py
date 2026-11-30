import json
from pathlib import Path
from tempfile import TemporaryDirectory
from storage import load_records, save_records

sample = [
    {"id": 1, "title": "Подтягивания", "category": "воркаут", "amount": 40, "completed": False},
    {"id": 2, "title": "Бег на 5 км", "category": "кардио", "amount": 30, "completed": True},
]

with TemporaryDirectory() as directory:
    folder = Path(directory)
    data_file = folder / "data.json"

    save_records(data_file, sample)
    loaded = load_records(data_file)
    assert loaded == sample

    empty_file = folder / "empty.json"
    save_records(empty_file, [])
    assert load_records(empty_file) == []

    broken_file = folder / "broken.json"
    broken_file.write_text("{неверный json", encoding="utf-8")
    try:
        load_records(broken_file)
    except json.JSONDecodeError:
        pass
    else:
        assert False, "JSONDecodeError не обнаружен"

    bad_struct_file = folder / "bad_struct.json"
    bad_struct_file.write_text('[{"id": 1, "title": "A"}]', encoding="utf-8")
    try:
        load_records(bad_struct_file)
    except ValueError:
        pass
    else:
        assert False, "ValueError не обнаружен"

    try:
        load_records(folder / "missing.json")
    except FileNotFoundError:
        pass
    else:
        assert False, "FileNotFoundError не обнаружен"

print("----------")
print("Все тесты storage.py пройдены!")
print("----------")
