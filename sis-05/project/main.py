
def add_student(students, student_id, name, grades):
    if student_id in students:
        raise ValueError("Student ID already exists")

    students[student_id] = {
        "name": name,
        "grades": grades
    }

    return students[student_id]

def calculate_average(grades):
    if not grades:
        raise ValueError("Grades list cannot be empty")

    return sum(grades) / len(grades)


def main():
    students = {}

    add_student(students, 1, "Alex", [85, 90, 95])
    add_student(students, 2, "John", [70, 80, 90])

    for student_id, student in students.items():
        average = calculate_average(student["grades"])

        print("Student:", student["name"])
        print("Average grade:", average)
        print("--------------------")


if __name__ == "__main__":
    main()
