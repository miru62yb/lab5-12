def word_counts(text):
    counts = {}
    for raw in text.lower().split():
        word = raw.strip(".,!?;:")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts
def print_counts(counts):
    for word, n in sorted(counts.items()):
        print(f"{word}: {n}")
def common_topics(first, second):
    return sorted(set(first) & set(second))
def all_topics(first, second):
    return sorted(set(first) | set(second))
def record_demo():
    record = {"title": "Лекция по Python", "hours": 2}
    record["hours"] = 3
    record["completed"] = False
    print(record)

    title, hours = (record["title"], record["hours"])
    print(title, hours)
my_records = [
    {"title": "Основы Python", "category": "лекция", "amount": 2},
    {"title": "Структуры данных", "category": "лекция", "amount": 2},
    {"title": "Работа со словарями", "category": "практика", "amount": 3},
    {"title": "Лабораторная по коллекциям", "category": "лабораторная", "amount": 4},
    {"title": "Множества и кортежи", "category": "практика", "amount": 2},
]
if __name__ == "__main__":
    print_counts(word_counts("Привет, мир! Привет; мир: это тест."))
    print(word_counts(""))
    print(common_topics(["python", "git", "sql"], ["sql", "linux", "python"]))
    print(all_topics(["python", "git", "sql"], ["sql", "linux", "python"]))
    record_demo()
