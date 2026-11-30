import json
from pathlib import Path
from logic import (
    add_record,
    delete_record,
    find_records,
    set_completed,
    statistics,
)
from storage import load_records, save_records


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Ошибка: значение не должно быть пустым")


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


def read_positive_int(prompt):
    while True:
        raw = input(prompt)
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число")
            continue
        if value <= 0:
            print("Ошибка: ID должен быть больше нуля")
            continue
        return value


def print_records(records):
    print("----------")
    if len(records) == 0:
        print("Нет записей")
    else:
        for record in sorted(records, key=lambda item: item["id"]):
            status = "выполнено" if record["completed"] else "не выполнено"
            print(
                f"ID: {record['id']} | {record['title']} | "
                f"Категория: {record['category']} | "
                f"{record['amount']} мин | Статус: {status}"
            )
    print("----------")


def print_statistics(records):
    stats = statistics(records)
    print("----------")
    print(f"Всего записей: {stats['total_count']}")
    print(f"Выполнено: {stats['completed_count']}")
    print(f"Не выполнено: {stats['uncompleted_count']}")
    print(f"Общая продолжительность: {stats['total_amount']} мин")
    if len(stats["by_category"]) > 0:
        print("По категориям:")
        for category in sorted(stats["by_category"]):
            print(f"  {category}: {stats['by_category'][category]} мин")
    print("----------")


def handle_save(path, records):
    try:
        save_records(path, records)
    except OSError as error:
        print(f"Ошибка сохранения файла: {error}")
        return False
    print("Данные успешно сохранены")
    return True


def main():
    data_path = Path(__file__).resolve().parent / "data.json"

    try:
        records = load_records(data_path)
    except FileNotFoundError:
        records = []
        print("Файл data.json не найден. Начинаем с пустого списка.")
    except UnicodeError:
        print("Ошибка запуска: неверная кодировка data.json (требуется UTF-8).")
        return
    except json.JSONDecodeError as error:
        print(f"Ошибка запуска: повреждённый JSON ({error}).")
        return
    except ValueError as error:
        print(f"Ошибка запуска: неверная структура данных ({error}).")
        return
    except OSError as error:
        print(f"Ошибка запуска: нет доступа к файлу ({error}).")
        return

    while True:
        print("\n=== План тренировок ===")
        print("1. Показать записи")
        print("2. Добавить запись")
        print("3. Найти записи")
        print("4. Изменить статус")
        print("5. Удалить запись")
        print("6. Показать статистику")
        print("7. Сохранить данные")
        print("8. Выйти")

        choice = input("Выберите команду (1-8): ").strip()

        if choice == "1":
            print_records(records)

        elif choice == "2":
            title = read_non_empty("Название тренировки: ")
            category = read_non_empty("Категория: ")
            amount = read_non_negative_int("Продолжительность (в минутах): ")
            created = add_record(records, title, category, amount)
            print("----------")
            print(f"Добавлена запись с ID {created['id']}")
            print("----------")

        elif choice == "3":
            query = input("Введите подстроку для поиска: ").strip()
            if not query:
                print("Ошибка: поисковый запрос не должен быть пустым")
                continue
            found = find_records(records, query)
            if len(found) == 0:
                print("----------")
                print("Ничего не найдено")
                print("----------")
            else:
                print_records(found)

        elif choice == "4":
            record_id = read_positive_int("Введите ID записи: ")
            while True:
                status_input = input("Новый статус (1 - выполнено, 0 - не выполнено): ").strip()
                if status_input == "1":
                    new_status = True
                    break
                if status_input == "0":
                    new_status = False
                    break
                print("Ошибка: введите 1 или 0")
            if set_completed(records, record_id, new_status):
                print("Статус успешно обновлён")
            else:
                print(f"Запись с ID {record_id} не найдена")

        elif choice == "5":
            record_id = read_positive_int("Введите ID записи для удаления: ")
            confirm = input("Подтвердите удаление (введите 'да'): ").strip().lower()
            if confirm != "да":
                print("Удаление отменено")
                continue
            if delete_record(records, record_id):
                print("Запись удалена")
            else:
                print(f"Запись с ID {record_id} не найдена")

        elif choice == "6":
            print_statistics(records)

        elif choice == "7":
            handle_save(data_path, records)

        elif choice == "8":
            while True:
                answer = input("Сохранить данные перед выходом? (да/нет): ").strip().lower()
                if answer == "да":
                    if handle_save(data_path, records):
                        print("Выход из программы")
                        return
                    break
                elif answer == "нет":
                    print("Выход без сохранения")
                    return
                else:
                    print("Пожалуйста, введите 'да' или 'нет'")
        else:
            print("Неизвестная команда. Введите число от 1 до 8.")


if __name__ == "__main__":
    main()
