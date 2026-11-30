from pathlib import Path
from files_lab import read_matrix, selected_sum
from table import column_sums, row_sums


def read_positive_integer():
    while True:
        raw = input("Введите положительное целое число: ")
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: не целое число")
            continue
        if value <= 0:
            print("Ошибка: должно быть больше нуля")
            continue
        return value


def main():
    print("1. Проверка надёжного ввода")
    size = read_positive_integer()
    print("----------")
    print(f"Принято число: {size}")
    print("----------")

    print("2. Чтение матрицы и создание отчёта")
    folder = Path(__file__).resolve().parent
    input_path = folder / "matrix.txt"
    output_path = folder / "report.txt"

    try:
        matrix = read_matrix(input_path)
    except FileNotFoundError:
        print("Ошибка: файл matrix.txt не найден")
        return
    except UnicodeError:
        print("Ошибка: неверная кодировка файла (требуется UTF-8)")
        return
    except ValueError as error:
        print(f"Ошибка формата данных: {error}")
        return
    except OSError as error:
        print(f"Ошибка доступа при чтении: {error}")
        return

    r_sums = row_sums(matrix)
    c_sums = column_sums(matrix)
    var_sum = selected_sum(matrix)

    report_lines = [
        "Суммы строк: " + " ".join(str(x) for x in r_sums),
        "Суммы столбцов: " + " ".join(str(x) for x in c_sums),
        f"Результат варианта: {var_sum}",
    ]

    try:
        with open(output_path, "w", encoding="utf-8") as file:
            file.write("\n".join(report_lines) + "\n")
    except OSError as error:
        print(f"Ошибка доступа при записи отчёта: {error}")
        return

    print("----------")
    for line in report_lines:
        print(line)
    print("Отчёт успешно сохранён в report.txt")
    print("----------")


if __name__ == "__main__":
    main()
