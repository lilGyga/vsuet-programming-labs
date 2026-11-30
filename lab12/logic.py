def validate_records(records):
    """Проверить корректность списка записей. Не изменяет список.
    При нарушении правил выбрасывает ValueError.
    """
    if not isinstance(records, list):
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"Запись {index}: ожидался словарь")

        for field in ("id", "title", "category", "amount", "completed"):
            if field not in record:
                raise ValueError(f"Запись {index}: отсутствует поле '{field}'")

        record_id = record["id"]
        title = record["title"]
        category = record["category"]
        amount = record["amount"]
        completed = record["completed"]

        if type(record_id) is not int or record_id <= 0:
            raise ValueError(f"Запись {index}: 'id' должен быть положительным целым числом")
        if record_id in seen_ids:
            raise ValueError(f"Запись {index}: повторяющийся id={record_id}")
        seen_ids.add(record_id)

        if not isinstance(title, str) or title.strip() == "":
            raise ValueError(f"Запись {index}: 'title' должно быть непустой строкой")

        if not isinstance(category, str) or category.strip() == "":
            raise ValueError(f"Запись {index}: 'category' должно быть непустой строкой")

        if type(amount) is not int or amount < 0:
            raise ValueError(f"Запись {index}: 'amount' должно быть целым числом >= 0")

        if type(completed) is not bool:
            raise ValueError(f"Запись {index}: 'completed' должно быть логическим значением")


def add_record(records, title, category, amount):
    """Добавить новую запись в список records (изменяет список).
    Возвращает созданный словарь записи. При неверных данных выбрасывает ValueError.
    """
    if not isinstance(title, str) or title.strip() == "":
        raise ValueError("Название не должно быть пустым")
    if not isinstance(category, str) or category.strip() == "":
        raise ValueError("Категория не должна быть пустой")
    if type(amount) is not int or amount < 0:
        raise ValueError("Продолжительность должна быть целым числом >= 0")

    if len(records) == 0:
        new_id = 1
    else:
        new_id = max(record["id"] for record in records) + 1

    new_record = {
        "id": new_id,
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False,
    }
    records.append(new_record)
    return new_record


def find_records(records, query):
    """Найти записи по непустой подстроке в названии без учёта регистра.
    Не изменяет исходный список. Возвращает новый список подходящих записей.
    """
    if not isinstance(query, str) or query.strip() == "":
        raise ValueError("Поисковый запрос не должен быть пустым")

    needle = query.strip().lower()
    result = []
    for record in records:
        if needle in record["title"].lower():
            result.append(record)
    return result


def set_completed(records, record_id, completed):
    """Установить статус completed для записи с указанным record_id (изменяет запись).
    Возвращает True при успехе и False, если запись с таким ID не найдена.
    """
    if type(completed) is not bool:
        raise ValueError("Статус должен быть логическим значением")

    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True
    return False


def delete_record(records, record_id):
    """Удалить запись по record_id (изменяет список).
    Возвращает True при успехе и False, если запись с таким ID не найдена.
    """
    for index, record in enumerate(records):
        if record["id"] == record_id:
            records.pop(index)
            return True
    return False


def statistics(records):
    """Посчитать статистику по списку записей. Не изменяет исходный список.
    Возвращает словарь с полями total_count, completed_count,
    uncompleted_count, total_amount и by_category.
    """
    completed_count = 0
    total_amount = 0
    by_category = {}

    for record in records:
        if record["completed"]:
            completed_count += 1
        total_amount += record["amount"]
        category = record["category"].strip()
        by_category[category] = by_category.get(category, 0) + record["amount"]

    total_count = len(records)
    return {
        "total_count": total_count,
        "completed_count": completed_count,
        "uncompleted_count": total_count - completed_count,
        "total_amount": total_amount,
        "by_category": by_category,
    }
