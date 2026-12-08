# Dict keyed by Student ID (S1, S2...) so duplicate names don't overwrite each other.
# (Not a set: unordered/no key-value pairs. Not a tuple: immutable.\ and not a list: no unique keys for searching/editing/deleting.)
students = {}


def generate_student_id():
    # Auto-generates sequential IDs: S1, S2, S3...
    return f"S{len(students) + 1}"


def get_grade(mark):
    # Inclusive scale: 90 -> A, 80 -> B, 70 -> C, 60 -> D, below 60 -> E
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student():
    student_id = generate_student_id()
    print(f"Assigning Student ID: {student_id}")

    # Validate non-empty name
    while True:
        name = input("Enter student name: ").strip()
        if name:
            break
        print("Name cannot be empty. Please try again.")

    # Validate numeric mark between 0 and 100
    while True:
        raw_mark = input(f"Enter mark for {name} (0-100): ").strip()
        try:
            mark = float(raw_mark)
            if 0 <= mark <= 100:
                mark = int(mark) if mark.is_integer() else mark
                break
            else:
                print("Mark must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number between 0 and 100.")

    # Inner dict keeps fields clearly labeled and editable (unlike a tuple)
    students[student_id] = {"name": name, "mark": mark}
    print(f"Added {student_id} - {name} with mark {mark} (Grade: {get_grade(mark)}).")


def show_results():
    # Avoid division-by-zero if no students have been added yet
    if not students:
        print("\nNo students added yet. Add a student first.")
        return

    print(f"\n{'ID':<6} {'Name':<15} {'Mark':<8} {'Grade':<5}")
    print("-" * 37)

    # List keeps duplicate marks for an accurate average (a set would drop duplicates)
    marks = []
    for student_id, info in students.items():
        name = info["name"]
        mark = info["mark"]
        grade = get_grade(mark)
        marks.append(mark)
        print(f"{student_id:<6} {name:<15} {mark:<8} {grade:<5}")

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("-" * 37)
    print(f"Average: {average:.1f}   Highest: {highest}   Lowest: {lowest}")


def main():
    while True:
        print("\n--- Student Grade Manager ---")
        print("1. Add student")
        print("2. Show results")
        print("3. Quit")

        choice = input("Choose an option (1/2/3): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_results()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


# Run menu only when this file is executed directly
if __name__ == "__main__":
    main()