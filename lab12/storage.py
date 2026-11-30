import json
from logic import validate_records


def load_records(path):
    """Загрузить и проверить список записей из JSON-файла в UTF-8.
    При отсутствии файла или ошибке формата/кодировки выбрасывает исключение.
    """
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    validate_records(data)
    return data


def save_records(path, records):
    """Проверить и сохранить список записей в JSON-файл в UTF-8.
    Не изменяет исходный список.
    """
    validate_records(records)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)
