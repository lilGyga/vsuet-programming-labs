from table import column_sums, diagonal_pattern, row_sums, transform

assert row_sums([[1, 2, 3], [4, 5, 6]]) == [6, 15]
assert column_sums([[1, 2, 3], [4, 5, 6]]) == [5, 7, 9]

assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]

assert row_sums([[1], [-1], [0]]) == [1, -1, 0]
assert column_sums([[1], [-1], [0]]) == [0]

assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

assert diagonal_pattern(3) == [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0],
]

original = [[-2, 0, 3], [4, -5, 6]]
saved_copy = [row.copy() for row in original]
result = transform(original)
assert result == [[-2, 0, 0], [4, 0, 6]]

result[0][0] = 999
assert original == saved_copy

print("----------")
print("Все проверки лабораторной работы 9 пройдены!")
print("----------")
