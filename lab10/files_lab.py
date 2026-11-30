def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()

    if len(lines) == 0:
        raise ValueError("Файл пуст")

    header_parts = lines[0].split()
    if len(header_parts) != 2:
        raise ValueError("Строка 1: ожидалось два целых числа (строки и столбцы)")

    try:
        rows = int(header_parts[0])
        cols = int(header_parts[1])
    except ValueError:
        raise ValueError("Строка 1: размеры таблицы должны быть целыми числами")

    if rows <= 0 or cols <= 0:
        raise ValueError("Строка 1: размеры таблицы должны быть больше нуля")

    data_lines = lines[1:]
    if len(data_lines) != rows:
        raise ValueError(f"Ожидалось строк данных: {rows}, получено: {len(data_lines)}")

    matrix = []
    for line_num, line in enumerate(data_lines, start=2):
        if line.strip() == "":
            raise ValueError(f"Строка {line_num}: пустая строка")
        parts = line.split()
        if len(parts) != cols:
            raise ValueError(f"Строка {line_num}: ожидалось чисел {cols}, получено {len(parts)}")
        row = []
        for part in parts:
            try:
                row.append(int(part))
            except ValueError:
                raise ValueError(f"Строка {line_num}: '{part}' не является целым числом")
        matrix.append(row)

    return matrix


def selected_sum(matrix):
    total = 0
    for row in matrix:
        for num in row:
            if num % 2 != 0:
                total += num
    return total
