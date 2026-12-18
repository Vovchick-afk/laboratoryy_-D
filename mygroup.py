groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5],
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4],
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5],
    },
    {
        "name": "Мария",
        "surname": "Соколова",
        "exams": ["Математика", "БД", "Python"],
        "marks": [5, 4, 5],
    },
    {
        "name": "Дмитрий",
        "surname": "Волков",
        "exams": ["Физика", "ОС", "Сети"],
        "marks": [3, 4, 3],
    },
]


def get_average_mark(student):
    marks = student.get("marks", [])
    return sum(marks) / len(marks) if marks else 0.0


def print_students(students):
    print(
        "Имя".ljust(15),
        "Фамилия".ljust(15),
        "Экзамены".ljust(35),
        "Оценки".ljust(20),
        "Средний".ljust(10),
    )
    for student in students:
        avg = get_average_mark(student)
        print(
            student["name"].ljust(15),
            student["surname"].ljust(15),
            str(student["exams"]).ljust(35),
            str(student["marks"]).ljust(20),
            f"{avg:.2f}".ljust(10),
        )


def filter_students_by_avg(students, min_avg):
    return [student for student in students if get_average_mark(student) > min_avg]


if __name__ == "__main__":
    print("Все студенты:")
    print_students(groupmates)

    while True:
        raw = input("\nВведите минимальный средний балл: ").strip().replace(",", ".")
        try:
            threshold = float(raw)
            break
        except ValueError:
            print("Ошибка: введите число, например 4.0 или 4.3")

    result = filter_students_by_avg(groupmates, threshold)
    print(f"\nСтуденты со средним баллом выше {threshold}:")
    if result:
        print_students(result)
    else:
        print("Подходящих студентов не найдено.")