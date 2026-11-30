def row_sums(matrix):
    result = []
    for row in matrix:
        result.append(sum(row))
    return result


def column_sums(matrix):
    if len(matrix) == 0:
        return []
    cols = len(matrix[0])
    result = []
    for col in range(cols):
        total = 0
        for row in matrix:
            total += row[col]
        result.append(total)
    return result


def diagonal_pattern(size):
    matrix = []
    for row in range(size):
        current_row = []
        for col in range(size):
            if row == col:
                current_row.append(0)
            elif row < col:
                current_row.append(1)
            else:
                current_row.append(2)
        matrix.append(current_row)
    return matrix


def transform(matrix):
    result = []
    for row in matrix:
        new_row = []
        for num in row:
            if num % 2 != 0:
                new_row.append(0)
            else:
                new_row.append(num)
        result.append(new_row)
    return result
