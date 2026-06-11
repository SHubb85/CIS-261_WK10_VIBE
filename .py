#Shawn Hubbard
#CIS261
# WK10 VIBE coding

#WK10 VIBE coding-"Student Grade Calculator"""

import os

FILE_NAME = os.path.join(os.path.dirname(__file__), "student_grades.txt")


def calculate_average(test1, test2, test3):
    """Return the average of three test scores."""
    return (test1 + test2 + test3) / 3.0


def calculate_grade(average):
    """Return the letter grade for a numeric average."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students(file_name=FILE_NAME):
    """Load student records from the pipe-delimited file."""
    students = []
    if not os.path.exists(file_name):
        print(f"No existing data file found. A new file will be created: {file_name}")
        return students

    try:
        with open(file_name, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                try:
                    name, student_id, test1, test2, test3, average, grade = parts
                    students.append({
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    })
                except ValueError:
                    print(f"Skipping invalid numeric values on line {line_number}.")
                    continue
        print(f"Loaded {len(students)} student record(s) from {file_name}.")
    except OSError as error:
        print(f"Error reading file: {error}")

    return students


def save_students(students, file_name=FILE_NAME):
    """Save student records to the pipe-delimited file."""
    try:
        with open(file_name, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|{student['test1']:.2f}|"
                    f"{student['test2']:.2f}|{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}\n"
                )
        print(f"Student records saved to {file_name}.")
    except OSError as error:
        print(f"Error writing file: {error}")


def add_student(students):
    """Prompt the user to add one student record."""
    print("\nAdd a new student record")
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be blank.")
        return

    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be blank.")
        return

    try:
        test1 = float(input("Enter Test 1 score: "))
        test2 = float(input("Enter Test 2 score: "))
        test3 = float(input("Enter Test 3 score: "))
    except ValueError:
        print("Invalid score entered. Please enter numeric values.")
        return

    avg = calculate_average(test1, test2, test3)
    grade = calculate_grade(avg)

    students.append({
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": avg,
        "grade": grade,
    })

    save_students(students)
    print(f"Student {name} added successfully.")


def display_students(students):
    """Display all student records in a formatted table."""
    if not students:
        print("No student records to display.")
        return

    print("\nStudent Grade Report")
    print("-" * 95)
    print(f"{'Name':<18} {'ID':<10} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Average':>10} {'Grade':>6}")
    print("-" * 95)
    for student in students:
        print(
            f"{student['name']:<18} {student['id']:<10} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} {student['test3']:>8.2f} "
            f"{student['average']:>10.2f} {student['grade']:>6}"
        )
    print("-" * 95)


def search_student(students):
    """Search for a student by name (case-insensitive)."""
    name = input("Enter student name to search: ").strip().lower()
    if not name:
        print("Search value cannot be blank.")
        return

    found = [student for student in students if name in student['name'].lower()]
    if not found:
        print("No matching student found.")
        return

    print("\nMatching students:")
    for student in found:
        print(
            f"Name: {student['name']}, ID: {student['id']}, "
            f"Scores: {student['test1']:.2f}, {student['test2']:.2f}, {student['test3']:.2f}, "
            f"Average: {student['average']:.2f}, Grade: {student['grade']}"
        )


def display_statistics(students):
    """Display class statistics."""
    if not students:
        print("No student records available for statistics.")
        return

    averages = [student['average'] for student in students]
    highest = max(averages)
    lowest = min(averages)
    class_average = sum(averages) / len(averages)

    print("\nClass Statistics")
    print("-" * 40)
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average:  {lowest:.2f}")
    print(f"Class average:   {class_average:.2f}")
    print("-" * 40)


def show_menu():
    """Show the program menu."""
    print("\nStudent Grade Calculator")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search student")
    print("4. Show class statistics")
    print("5. Save records")
    print("6. Load records from file")
    print("ESC. Exit")


def main():
    """Run the main application loop."""
    students = load_students()
    print("\nType ESC at the menu prompt to exit the program.")

    while True:
        show_menu()
        choice = input("Choose an option: ").strip().lower()

        if choice in ("esc", "escape"):
            print("Saving records before exit...")
            save_students(students)
            print("Goodbye!")
            break

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_statistics(students)
        elif choice == "5":
            save_students(students)
        elif choice == "6":
            students = load_students()
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
