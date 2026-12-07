# ============================================================
# Student Grade Manager - Week 1, Day 2 (Social Eagle AI)
# Stores student marks, works out grades, and prints a results
# table with the class average, highest and lowest mark.
# ============================================================

# STORAGE CHOICE: a list of dictionaries.
# Each student looks like: {"name": "Priya", "mark": 92}
# - A list keeps students in the order they were added.
# - A dictionary keyed by name ({"Priya": 92}) would OVERWRITE a
#   second Priya, so a list lets two students share a name.
students = []


# ------------------------------------------------------------
# get_grade: turns a mark (0-100) into a letter grade.
# Checks from the top grade down, so the first match wins.
# ">=" makes the boundaries inclusive: exactly 90 is an A.
# ------------------------------------------------------------
def get_grade(mark):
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


# ------------------------------------------------------------
# add_student: asks for a name and a mark, checks both are
# valid, then saves the student into the list.
# ------------------------------------------------------------
def add_student():
    # --- Step 1: get a name (keep asking until it's not empty) ---
    while True:
        name = input("Enter student name: ").strip()  # strip() removes extra spaces
        if name:  # an empty string counts as False, so this means "name is not empty"
            break
        print("Name cannot be empty. Please try again.")

    # --- Step 2: get a valid mark (keep asking until it's 0-100) ---
    while True:
        raw_mark = input(f"Enter mark for {name} (0-100): ").strip()
        try:
            # float() turns text into a number. Text like "abc" or an empty
            # input can't be converted, so Python raises a ValueError.
            mark = float(raw_mark)

            # The number must also be in range: rejects 105, -5, etc.
            if 0 <= mark <= 100:
                # Show 92.0 as 92, but keep 72.5 as it is.
                mark = int(mark) if mark.is_integer() else mark
                break  # valid mark, so leave the loop
            else:
                print("Mark must be between 0 and 100.")
        except ValueError:
            # Instead of crashing, we show a message and ask again.
            print("Invalid input. Please enter a number between 0 and 100.")

    # --- Step 3: handle duplicate names ---
    # Find students who already have this name (ignoring capital letters
    # and any "(2)" label we added earlier).
    existing = [s for s in students if s["name"].split(" (")[0].lower() == name.lower()]
    if existing:
        # Label the new one so the table isn't confusing: "Priya (2)"
        name = f"{name} ({len(existing) + 1})"

    # --- Step 4: save the student ---
    students.append({"name": name, "mark": mark})
    print(f"Added {name} with mark {mark} (Grade: {get_grade(mark)}).")


# ------------------------------------------------------------
# show_results: prints every student in an aligned table,
# then the class average, highest and lowest mark.
# ------------------------------------------------------------
def show_results():
    # If nobody has been added yet, stop here. Otherwise the average
    # below would divide by zero and crash the program.
    if not students:
        print("\nNo students added yet. Add a student first.")
        return

    # Make the Name column as wide as the longest name (+2 spaces of gap),
    # so long names don't push the other columns out of line.
    width = max(len("Name"), max(len(s["name"]) for s in students)) + 2

    # Table header. ":<{width}" means "left-align, padded to width characters".
    print(f"\n{'Name':<{width}} {'Mark':<8} {'Grade':<5}")
    print("-" * (width + 15))

    marks = []  # collect all marks here for the statistics
    for student in students:
        name = student["name"]
        mark = student["mark"]
        grade = get_grade(mark)
        marks.append(mark)
        print(f"{name:<{width}} {mark:<8} {grade:<5}")

    # Statistics using Python's built-in functions.
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("-" * (width + 15))
    # ":.1f" rounds the average to 1 decimal place, e.g. 76.3
    print(f"Average: {average:.1f}   Highest: {highest}   Lowest: {lowest}")


# ------------------------------------------------------------
# main: the menu loop. Keeps running until the user picks Quit.
# ------------------------------------------------------------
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
            break  # leaves the loop, so the program ends
        else:
            # Anything else (a word, a blank, "5") gets a message, not a crash.
            print("Invalid choice. Please enter 1, 2, or 3.")


# This line means: only run main() when this file is run directly
# (python grade_manager.py), not when it's imported by another file.
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Pressing Ctrl+C would normally show an error message (a traceback).
        # This exits politely instead.
        print("\nGoodbye!")
