def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()
    for index, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Запись {index}: ожидался словарь")

        for field in ("id", "userId", "title", "completed"):
            if field not in item:
                raise ValueError(f"Запись {index}: отсутствует обязательное поле '{field}'")

        task_id = item["id"]
        user_id = item["userId"]
        title = item["title"]
        completed = item["completed"]

        if type(task_id) is not int or task_id <= 0:
            raise ValueError(f"Запись {index}: поле 'id' должно быть положительным целым числом")
        if task_id in seen_ids:
            raise ValueError(f"Запись {index}: повторяющийся id={task_id}")
        seen_ids.add(task_id)

        if type(user_id) is not int or user_id <= 0:
            raise ValueError(f"Запись {index}: поле 'userId' должно быть положительным целым числом")

        if not isinstance(title, str) or title.strip() == "":
            raise ValueError(f"Запись {index}: поле 'title' должно быть непустой строкой")

        if type(completed) is not bool:
            raise ValueError(f"Запись {index}: поле 'completed' должно быть логическим значением")


def completion_counts(todos):
    counts = {}
    for task in todos:
        user_id = task["userId"]
        if user_id not in counts:
            counts[user_id] = 0
        if task["completed"]:
            counts[user_id] += 1
    return counts


def top_users(counts):
    if len(counts) == 0:
        return []
    max_done = max(counts.values())
    if max_done == 0:
        return []
    leaders = []
    for user_id, done in counts.items():
        if done == max_done:
            leaders.append(user_id)
    return sorted(leaders)


def leader_completed_tasks(todos):
    counts = completion_counts(todos)
    leaders = set(top_users(counts))
    result = []
    for task in todos:
        if task["userId"] in leaders and task["completed"]:
            result.append(task)
    return result


def select_tasks(todos, user_id, parameter=None):
    if type(parameter) is not int or parameter < 0:
        raise ValueError("Порог id должен быть целым неотрицательным числом")
    result = []
    for task in todos:
        if task["userId"] == user_id and task["id"] > parameter:
            result.append(task)
    return result
