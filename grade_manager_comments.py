# =============================================================================
# DATA STORAGE: Dictionary of Dictionaries
# Example structure:
#   students = {
#       "S1": {"name": "Priya", "mark": 92},
#       "S2": {"name": "Arun",  "mark": 78},
#       "S3": {"name": "Priya", "mark": 59},
#   }
#
# WHY A DICTIONARY KEYED BY STUDENT ID?
# 1. Handles duplicate names: Two students named "Priya" get different keys
#    ("S1" and "S3"), so the second Priya never overwrites the first.
#    (If we used name as the key, {"Priya": 92} would be overwritten!)
# 2. Fast, direct lookup: Finding a student by ID (students["S2"]) is instant.
# 3. Mutable & ordered: We can keep adding students dynamically, and Python
#    dictionaries preserve the exact order in which students were added.
#
# WHY NOT OTHER DATA STRUCTURES HERE?
# - NOT a Set: Sets are unordered, cannot store key-value pairs, and cannot
#   hold dictionaries (dicts are unhashable). Also, sets delete duplicates—if
#   two students had the exact same name and mark, a set would drop one!
# - NOT a Tuple: Tuples are immutable (fixed once created), so we cannot keep
#   adding new students to a tuple without rebuilding a brand-new tuple every time.
# - NOT just a List: A list of dicts would also work, but a dictionary keyed by
#   Student ID guarantees every ID is unique and makes future features like
#   searching, editing, or deleting by ID much cleaner.
# =============================================================================
students = {}


def generate_student_id():
    """
    Generates the next Student ID automatically.

    Rule enforced:
    - Must start with capital 'S'
    - Followed immediately by the next sequential number (S1, S2, S3, ...)

    Why auto-generate?
    It guarantees the rule is never broken by typos (like 's1', 'A1', or 'S5')
    and ensures no two students ever get the same ID.
    """
    next_number = len(students) + 1
    student_id = f"S{next_number}"
    return student_id


def get_grade(mark):
    """
    Converts a numeric mark (0-100) into a letter grade (A-E).

    Python checks if/elif conditions from top to bottom and stops at the FIRST
    match. Because boundaries are inclusive (90 is A, 80 is B, etc.), we use '>='.
    """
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
    """
    Collects, validates, and stores a new student record without crashing
    on blank entries, text instead of numbers, or out-of-range marks.
    """
    # Step 1: Create the next sequential ID (S1, S2, ...)
    student_id = generate_student_id()
    print(f"Assigning Student ID: {student_id}")

    # Step 2: Validate student name
    # 'while True' keeps asking until the user enters a non-empty name.
    while True:
        # .strip() removes leading/trailing spaces so pressing Spacebar counts as empty.
        name = input("Enter student name: ").strip()
        if name:
            break  # Valid name received; exit the loop.
        print("Name cannot be empty. Please try again.")

    # Step 3: Validate student mark (must be a number between 0 and 100)
    while True:
        raw_mark = input(f"Enter mark for {name} (0-100): ").strip()
        try:
            # float() converts text like "92" or "85.5" into a number.
            # If the user types "abc" or presses Enter, Python jumps to 'except ValueError'.
            mark = float(raw_mark)

            if 0 <= mark <= 100:
                # Keep whole numbers clean (92 instead of 92.0) while still allowing 85.5.
                mark = int(mark) if mark.is_integer() else mark
                break  # Valid mark received; exit the loop.
            else:
                print("Mark must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number between 0 and 100.")

    # Step 4: Store the student record inside the dictionary
    #
    # WHY A DICTIONARY FOR THE INNER RECORD {"name": name, "mark": mark}?
    # - Readable & self-documenting: info["name"] is clearer than info[0].
    # - Mutable: If we later add an "Update Mark" menu option, we can change
    #   students["S1"]["mark"] easily.
    # - Why NOT a Tuple like (name, mark)? Tuples are immutable (cannot update a
    #   student's mark later) and rely on index numbers (0, 1) that are easy to mix up.
    # - Why NOT a Set like {name, mark}? Sets have no fixed order, so you wouldn't
    #   know which item is the name and which is the mark.
    students[student_id] = {"name": name, "mark": mark}
    print(f"Added {student_id} - {name} with mark {mark} (Grade: {get_grade(mark)}).")


def show_results():
    """
    Prints an aligned table of all students along with the class average,
    highest mark, and lowest mark.
    """
    # Guard check: Prevents a ZeroDivisionError (sum / 0) if the user chooses
    # "Show results" before adding any students.
    if not students:
        print("\nNo students added yet. Add a student first.")
        return

    # Table header using f-string alignment:
    # :<6 means left-align inside a column 6 characters wide.
    print(f"\n{'ID':<6} {'Name':<15} {'Mark':<8} {'Grade':<5}")
    print("-" * 37)

    # WHY A LIST FOR 'marks' INSTEAD OF A SET OR TUPLE?
    # - WHY LIST: We need to append marks dynamically inside the loop AND keep
    #   duplicate marks. (If two students both score 92, BOTH 92s must be counted
    #   in the class average.)
    # - WHY NOT A SET: A set automatically removes duplicates! If marks were
    #   [92, 92, 60], a set {92, 60} would drop one 92 and give the WRONG average
    #   (76.0 instead of 81.3).
    # - WHY NOT A TUPLE: Tuples are immutable, so you cannot use .append() inside
    #   the loop to build them step by step.
    marks = []

    # .items() lets us unpack both the key (student_id) and value (info dict) at once.
    for student_id, info in students.items():
        name = info["name"]
        mark = info["mark"]
        grade = get_grade(mark)

        marks.append(mark)
        print(f"{student_id:<6} {name:<15} {mark:<8} {grade:<5}")

    # Built-in Python functions handle the class statistics cleanly.
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("-" * 37)
    # :.1f rounds the average to 1 decimal place (e.g., 76.3).
    print(f"Average: {average:.1f}   Highest: {highest}   Lowest: {lowest}")


def main():
    """
    Runs the interactive menu loop until the user chooses to quit.
    Handles invalid menu choices gracefully without crashing.
    """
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
            break  # Exits the menu loop and ends the program cleanly.
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


# Ensures main() runs only when this script is executed directly
# (and not if another Python file imports functions like get_grade from it).
if __name__ == "__main__":
    main()