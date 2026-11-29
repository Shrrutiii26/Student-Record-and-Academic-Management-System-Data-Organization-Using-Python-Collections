"""Student Record and Academic Management System - Unit 2
Demonstrates dictionaries, lists, tuples, and sets in a console application.
Data is stored in memory and is cleared when the program closes.
"""

students = {}  # Dictionary: roll number -> student profile


def read_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_number(prompt, minimum, maximum):
    while True:
        try:
            value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Enter a number from {minimum} to {maximum}.")
        except ValueError:
            print("Enter a valid number.")


def read_marks():
    count = int(read_number("Number of subjects (1-10): ", 1, 10))
    subjects = []  # List of subject names
    marks = []     # List of marks, matching the subject list
    for i in range(count):
        subject = read_nonempty(f"Subject {i + 1} name: ")
        mark = read_number(f"Mark for {subject} (0-100): ", 0, 100)
        subjects.append(subject)
        marks.append(mark)
    return subjects, marks


def average_marks(student):
    return sum(student["marks"]) / len(student["marks"])


def grade_for(average):
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"


def add_student():
    print("\n--- Add Student ---")
    roll = read_nonempty("Roll number: ")
    if roll in students:
        print("A record with that roll number already exists.")
        return

    name = read_nonempty("Name: ")
    department = read_nonempty("Department: ")
    registration = read_nonempty("Registration number: ")
    print("Date of birth")
    year = int(read_number("  Year (1900-2026): ", 1900, 2026))
    month = int(read_number("  Month (1-12): ", 1, 12))
    day = int(read_number("  Day (1-31): ", 1, 31))
    dob = (year, month, day)  # Tuple: fixed date components
    address = read_nonempty("Address: ")
    email = read_nonempty("Email ID: ")
    subjects, marks = read_marks()
    attendance = read_number("Attendance percentage (0-100): ", 0, 100)
    clubs_text = input("Student clubs (comma-separated, or press Enter for none): ").strip()
    clubs = {club.strip() for club in clubs_text.split(",") if club.strip()}  # Set: unique clubs

    students[roll] = {
        "registration": registration,
        "name": name,
        "department": department,
        "dob": dob,
        "address": address,
        "email": email,
        "subjects": subjects,
        "marks": marks,
        "attendance": attendance,
        "clubs": clubs,
    }
    print("Student record added.")


def show_student(roll, student):
    average = average_marks(student)
    print(f"\nRoll number   : {roll}")
    print(f"Registration  : {student['registration']}")
    print(f"Name          : {student['name']}")
    print(f"Department    : {student['department']}")
    year, month, day = student["dob"]
    print(f"Date of birth : {year:04d}-{month:02d}-{day:02d}")
    print(f"Address       : {student['address']}")
    print(f"Email         : {student['email']}")
    print("Subjects/marks:")
    for subject, mark in zip(student["subjects"], student["marks"]):
        print(f"  {subject}: {mark:g}")
    print(f"Average       : {average:.2f}")
    print(f"Grade         : {grade_for(average)}")
    print(f"Attendance    : {student['attendance']:.1f}%")
    print("Clubs         : " + (", ".join(sorted(student["clubs"])) if student["clubs"] else "None"))


def search_student():
    roll = input("Enter roll number to search: ").strip()
    student = students.get(roll)
    if student is None:
        print("Student not found.")
    else:
        show_student(roll, student)


def update_student():
    roll = input("Enter roll number to update: ").strip()
    student = students.get(roll)
    if student is None:
        print("Student not found.")
        return

    print("Press Enter to keep the current value.")
    for key, label in (("name", "Name"), ("department", "Department"),
                       ("registration", "Registration number"),
                       ("address", "Address"), ("email", "Email")):
        value = input(f"{label} [{student[key]}]: ").strip()
        if value:
            student[key] = value

    change_marks = input("Replace subjects and marks? (y/n): ").strip().lower()
    if change_marks == "y":
        student["subjects"], student["marks"] = read_marks()

    student["attendance"] = read_number("New attendance percentage (0-100): ", 0, 100)
    clubs_text = input("Replace clubs (comma-separated; blank means none): ").strip()
    student["clubs"] = {club.strip() for club in clubs_text.split(",") if club.strip()}
    print("Student record updated.")


def delete_student():
    roll = input("Enter roll number to delete: ").strip()
    if roll in students:
        del students[roll]
        print("Student record deleted.")
    else:
        print("Student not found.")


def display_records():
    if not students:
        print("No student records are available.")
        return
    for roll, student in students.items():
        show_student(roll, student)
        print("-" * 40)


def show_reports():
    if not students:
        print("No records available for reports.")
        return

    departments = {student["department"] for student in students.values()}  # Set of departments
    print("\nStudent count:", len(students))
    print("Departments:", ", ".join(sorted(departments)))

    for department in sorted(departments):
        print(f"\nStudents in {department}:")
        for roll, student in students.items():
            if student["department"].casefold() == department.casefold():
                print(f"  {roll} - {student['name']} (average {average_marks(student):.2f})")

    top_roll, top_student = max(students.items(), key=lambda item: average_marks(item[1]))
    print(f"\nHighest scorer: {top_student['name']} ({top_roll}) - "
          f"{average_marks(top_student):.2f}, Grade {grade_for(average_marks(top_student))}")


def main():
    while True:
        print("\n===== Student Record Management System =====")
        print("1. Add student")
        print("2. Search student")
        print("3. Update student")
        print("4. Delete student")
        print("5. Display all records")
        print("6. Reports (count, departments, highest scorer)")
        print("7. Exit")
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            display_records()
        elif choice == "6":
            show_reports()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
