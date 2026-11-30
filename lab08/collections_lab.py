def word_counts(text):
    counts = {}
    for raw_word in text.lower().split():
        word = raw_word.strip(".,!?;:")
        if len(word) > 0:
            counts[word] = counts.get(word, 0) + 1
    return counts


def print_word_counts(counts):
    if len(counts) == 0:
        print("Слов нет")
    else:
        for word in sorted(counts):
            print(f"{word}: {counts[word]}")


def common_topics(first, second):
    return sorted(set(first) & set(second))


def all_topics(first, second):
    return sorted(set(first) | set(second))


def totals_by_category(records):
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals


def titles_in_category(records, category):
    result = []
    for record in records:
        if record["category"] == category:
            result.append(record["title"])
    return result


def main():
    print("1. Частоты слов")
    text = input("Введите текст: ")
    counts = word_counts(text)
    print("----------")
    print_word_counts(counts)
    print("----------")

    print("2. Учебные интересы")
    first = input("Первый список тем через пробел: ").lower().split()
    second = input("Второй список тем через пробел: ").lower().split()
    print("----------")
    print(f"Общие темы: {common_topics(first, second)}")
    print(f"Все темы: {all_topics(first, second)}")
    print("----------")

    print("3. Запись и пара")
    lesson = {"title": "Python", "hours": 4}
    lesson["hours"] = 6
    lesson["completed"] = False
    pair = (lesson["title"], lesson["hours"])
    name, hours = pair
    print("----------")
    print(f"Запись: {lesson}")
    print(f"Распакованная пара: {name}, {hours}")
    print("----------")

    print("4. Вариант 4: Спортивные тренировки")
    workouts = [
        {"title": "Подтягивания", "category": "воркаут", "amount": 40},
        {"title": "Бег на 5 км", "category": "кардио", "amount": 30},
        {"title": "Жим лёжа", "category": "зал", "amount": 50},
        {"title": "Отжимания на брусьях", "category": "воркаут", "amount": 35},
        {"title": "Велотренажёр", "category": "кардио", "amount": 25},
    ]
    summary = totals_by_category(workouts)
    print("----------")
    print("Сводка по категориям (минуты):")
    for category in sorted(summary):
        print(f"{category}: {summary[category]}")
    print("----------")

    search_category = input("Введите категорию для поиска: ")
    found = titles_in_category(workouts, search_category)
    print("----------")
    print(f"Тренировки в категории '{search_category}': {found}")
    print("----------")


if __name__ == "__main__":
    main()
