from table import column_sums, diagonal_pattern, row_sums, transform


def print_matrix(matrix):
    for row in matrix:
        print(*row)


def main():
    print("1. Ввод прямоугольной матрицы")
    rows = int(input("Количество строк: "))
    columns = int(input("Количество столбцов: "))
    matrix = []
    for _ in range(rows):
        row = [int(part) for part in input("Строка таблицы: ").split()]
        while len(row) != columns:
            print(f"Нужно ровно {columns} чисел")
            row = [int(part) for part in input("Повторите строку: ").split()]
        matrix.append(row)

    print("----------")
    print(f"Суммы строк: {row_sums(matrix)}")
    print(f"Суммы столбцов: {column_sums(matrix)}")
    print("----------")

    print("2. Вариант 4: замена нечётных элементов нулями")
    transformed = transform(matrix)
    print("----------")
    print("Исходная матрица:")
    print_matrix(matrix)
    print("Новая матрица:")
    print_matrix(transformed)
    print("----------")

    print("3. Диагональный узор")
    size = int(input("Введите размер квадратной таблицы (>= 1): "))
    pattern = diagonal_pattern(size)
    print("----------")
    print_matrix(pattern)
    print("----------")


if __name__ == "__main__":
    main()
