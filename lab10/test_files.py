from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, selected_sum

with TemporaryDirectory() as directory:
    folder = Path(directory)

    p1 = folder / "m1.txt"
    p1.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(p1) == [[7, -1]]

    p2 = folder / "m2.txt"
    p2.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(p2) == [[0]]

    p3 = folder / "empty.txt"
    p3.write_text("", encoding="utf-8")
    try:
        read_matrix(p3)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    p4 = folder / "bad_header.txt"
    p4.write_text("0 3\n", encoding="utf-8")
    try:
        read_matrix(p4)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    p5 = folder / "short_row.txt"
    p5.write_text("1 2\n1\n", encoding="utf-8")
    try:
        read_matrix(p5)
    except ValueError as error:
        assert "2" in str(error)
    else:
        assert False, "Ошибка не обнаружена"

    p6 = folder / "bad_cell.txt"
    p6.write_text("1 2\n1 x\n", encoding="utf-8")
    try:
        read_matrix(p6)
    except ValueError as error:
        assert "2" in str(error)
    else:
        assert False, "Ошибка не обнаружена"

    p7 = folder / "extra_row.txt"
    p7.write_text("1 1\n1\n2\n", encoding="utf-8")
    try:
        read_matrix(p7)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    missing = folder / "no_such_file.txt"
    try:
        read_matrix(missing)
    except FileNotFoundError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

assert selected_sum([[1, -2, 3], [4, 0, -6]]) == 4
assert selected_sum([[2, 4], [6, 8]]) == 0
assert selected_sum([[5]]) == 5
assert selected_sum([]) == 0

print("----------")
print("Все проверки лабораторной работы 10 пройдены!")
print("----------")
