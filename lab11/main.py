import json
from pathlib import Path
from analysis import (
    completion_counts,
    leader_completed_tasks,
    select_tasks,
    top_users,
    validate_todos,
)


def read_positive_int(prompt):
    while True:
        raw = input(prompt)
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число")
            continue
        if value <= 0:
            print("Ошибка: число должно быть больше нуля")
            continue
        return value


def read_non_negative_int(prompt):
    while True:
        raw = input(prompt)
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число")
            continue
        if value < 0:
            print("Ошибка: число не может быть отрицательным")
            continue
        return value


def main():
    folder = Path(__file__).resolve().parent
    input_path = folder / "todos.json"
    leaders_path = folder / "leaders.json"
    selected_path = folder / "selected.json"

    try:
        with open(input_path, "r", encoding="utf-8") as file:
            todos = json.load(file)
        validate_todos(todos)
    except FileNotFoundError:
        print("Ошибка: файл todos.json не найден")
        return
    except UnicodeError:
        print("Ошибка: неверная кодировка файла (требуется UTF-8)")
        return
    except json.JSONDecodeError as error:
        print(f"Ошибка синтаксиса JSON: {error}")
        return
    except ValueError as error:
        print(f"Ошибка структуры данных: {error}")
        return
    except OSError as error:
        print(f"Ошибка доступа при чтении: {error}")
        return

    counts = completion_counts(todos)
    leaders = top_users(counts)
    leaders_tasks = leader_completed_tasks(todos)

    print("----------")
    print("Завершённые задачи по пользователям:")
    for uid in sorted(counts):
        print(f"Пользователь {uid}: {counts[uid]}")
    print(f"Лидеры: {leaders}")
    print("----------")

    try:
        with open(leaders_path, "w", encoding="utf-8") as file:
            json.dump(leaders_tasks, file, ensure_ascii=False, indent=2)
        print(f"Задачи лидеров сохранены в {leaders_path.name}")
    except OSError as error:
        print(f"Ошибка записи leaders.json: {error}")
        return

    print("----------")
    print("Вариант 4: отбор задач пользователя с id больше порога")
    user_id = read_positive_int("Введите user_id: ")
    threshold = read_non_negative_int("Введите порог id (>= 0): ")
    selected = select_tasks(todos, user_id, threshold)

    try:
        with open(selected_path, "w", encoding="utf-8") as file:
            json.dump(selected, file, ensure_ascii=False, indent=2)
    except OSError as error:
        print(f"Ошибка записи selected.json: {error}")
        return

    print("----------")
    print(f"Найдено задач: {len(selected)}")
    for task in selected:
        print(f"id={task['id']}: {task['title']} (выполнено: {task['completed']})")
    print(f"Результат сохранён в {selected_path.name}")
    print("----------")


if __name__ == "__main__":
    main()
