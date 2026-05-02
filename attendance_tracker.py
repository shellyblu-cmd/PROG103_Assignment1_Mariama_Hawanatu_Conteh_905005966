# =============================================================================
#  PROGRAM     : Attendance Tracking System (ATS)
#  MODULE      : PROG103 - Principles of Structured Programming
#  AUTHOR      : [Your Name Here]
#  STUDENT ID  : [Your Student ID Here]
#  LECTURER    : Mr. Elijah Fullah
#  INSTITUTION : Limkokwing University of Creative Technology - Sierra Leone
#  DATE        : April 2026
#  SDG LINK    : SDG 4 - Quality Education
# =============================================================================
#  DESCRIPTION:
#  This is a terminal-based Attendance Tracking System that helps teachers
#  and lecturers record, monitor and analyse student attendance. It supports
#  multiple students and multiple sessions, calculates attendance percentages,
#  flags students at risk of failing due to poor attendance, and generates a
#  clear classroom report.
#
#  The program is fully built on STRUCTURED PROGRAMMING principles:
#       - Variables and Constants
#       - Multiple Data Types (string, int, float, bool, list, dict)
#       - Decision Structures (if / elif / else)
#       - Iteration (for-loops and while-loops)
#       - Functions (modular design - one task per function)
# =============================================================================


# -----------------------------------------------------------------------------
# SECTION 1: CONSTANTS
# Constants use UPPERCASE by Python convention. These values do not change
# while the program runs; keeping them at the top makes the program easy to
# update later (e.g. changing the pass mark only requires editing one line).
# -----------------------------------------------------------------------------
SCHOOL_NAME = "Limkokwing University - Sierra Leone"
COURSE_CODE = "PROG103"
MIN_ATTENDANCE_PERCENT = 75.0    # Minimum % required to be eligible for exams
MAX_STUDENTS = 100               # Safety limit on class size
LINE = "=" * 60                  # A reusable banner line for clean output


# -----------------------------------------------------------------------------
# SECTION 2: GLOBAL DATA STORE
# We use a Python LIST of DICTIONARIES to store student records.
# Each dictionary represents one student and looks like:
#   {
#       "id":        "STU001",     -> string
#       "name":      "Aminata",    -> string
#       "present":   8,            -> integer
#       "absent":    2,            -> integer
#       "is_active": True          -> boolean
#   }
# -----------------------------------------------------------------------------
students = []   # The master list - starts empty


# -----------------------------------------------------------------------------
# SECTION 3: HELPER / UTILITY FUNCTIONS
# Small reusable functions that keep the rest of the code clean.
# -----------------------------------------------------------------------------

def show_banner(title):
    """Print a nice formatted banner with a given title.
    Used to make every menu and report visually clear."""
    print("\n" + LINE)
    print(title.center(60))
    print(LINE)


def pause():
    """Pause the screen so the user can read the output before continuing."""
    input("\nPress ENTER to continue...")


def get_positive_number(prompt):
    """Ask the user for a number and keep asking until they give a valid
    non-negative integer. This is INPUT VALIDATION using a while-loop and
    if/else - it prevents the program from crashing on bad input."""
    while True:
        value = input(prompt).strip()
        if value.isdigit():          # isdigit() is True only for whole numbers
            return int(value)
        else:
            print("  [!] Please enter a valid whole number (0 or above).")


def find_student_index(student_id):
    """Search the students list for a given ID.
    Returns the position (index) if found, or -1 if not found.
    This is a classic LINEAR SEARCH using a for-loop."""
    for i in range(len(students)):
        if students[i]["id"].lower() == student_id.lower():
            return i
    return -1


# -----------------------------------------------------------------------------
# SECTION 4: CORE FUNCTIONS - one feature per function (MODULARITY)
# -----------------------------------------------------------------------------

def add_student():
    """Add a new student to the system."""
    show_banner("ADD NEW STUDENT")

    # Decision: check if the class is already full
    if len(students) >= MAX_STUDENTS:
        print(f"[!] Class is full. Maximum is {MAX_STUDENTS} students.")
        return

    student_id = input("Enter Student ID (e.g. STU001): ").strip().upper()

    # Validate: ID must not be empty and must not already exist
    if student_id == "":
        print("[!] Student ID cannot be empty.")
        return

    if find_student_index(student_id) != -1:
        print(f"[!] A student with ID '{student_id}' already exists.")
        return

    name = input("Enter Student Full Name: ").strip().title()
    if name == "":
        print("[!] Name cannot be empty.")
        return

    # Build the new student dictionary and add it to the list
    new_student = {
        "id": student_id,
        "name": name,
        "present": 0,
        "absent": 0,
        "is_active": True
    }
    students.append(new_student)
    print(f"\n[+] Student '{name}' (ID: {student_id}) added successfully.")


def mark_attendance():
    """Mark attendance for a single classroom session.
    The teacher is asked, for each student, whether they are Present or Absent.
    This function uses a for-loop to go through every student."""
    show_banner("MARK ATTENDANCE FOR TODAY'S SESSION")

    # Decision: cannot mark attendance if no students have been added
    if len(students) == 0:
        print("[!] No students in the system. Please add students first.")
        return

    print("For each student, type:  P = Present   A = Absent   S = Skip\n")

    # Loop through every student in the list
    for student in students:
        # Skip students who have been marked inactive (e.g. dropped out)
        if not student["is_active"]:
            continue

        while True:    # keep asking until valid input is given
            choice = input(f"  {student['id']} - {student['name']}: ").strip().upper()

            if choice == "P":
                student["present"] += 1
                print("     -> Marked PRESENT")
                break
            elif choice == "A":
                student["absent"] += 1
                print("     -> Marked ABSENT")
                break
            elif choice == "S":
                print("     -> Skipped")
                break
            else:
                print("     [!] Invalid choice. Please enter P, A or S.")

    print("\n[+] Attendance for this session has been recorded.")


def calculate_percentage(present, absent):
    """Calculate the attendance percentage for one student.
    Returns a float. Handles the divide-by-zero case safely."""
    total_sessions = present + absent
    if total_sessions == 0:
        return 0.0
    return (present / total_sessions) * 100


def get_status(percentage):
    """Return a status label based on the attendance percentage.
    Demonstrates DECISION STRUCTURES with multiple if / elif / else branches."""
    if percentage >= 90:
        return "EXCELLENT"
    elif percentage >= 75:
        return "GOOD"
    elif percentage >= 50:
        return "AT RISK"
    elif percentage > 0:
        return "CRITICAL"
    else:
        return "NO DATA"


def view_all_students():
    """Display every student with their attendance summary in a neat table."""
    show_banner("ALL STUDENTS - ATTENDANCE SUMMARY")

    if len(students) == 0:
        print("[!] No students to display.")
        return

    # Print the table header
    print(f"{'ID':<10}{'NAME':<22}{'PRES':>6}{'ABS':>6}{'%':>8}  STATUS")
    print("-" * 60)

    # Loop through and print one row per student
    for s in students:
        percent = calculate_percentage(s["present"], s["absent"])
        status = get_status(percent)
        active_tag = "" if s["is_active"] else " (inactive)"
        print(f"{s['id']:<10}{(s['name']+active_tag):<22}"
              f"{s['present']:>6}{s['absent']:>6}{percent:>7.1f}%  {status}")

    print("-" * 60)
    print(f"Total students: {len(students)}")


def search_student():
    """Search for one student by ID and show full details."""
    show_banner("SEARCH STUDENT")

    if len(students) == 0:
        print("[!] No students in the system yet.")
        return

    student_id = input("Enter Student ID to search: ").strip().upper()
    index = find_student_index(student_id)

    if index == -1:
        print(f"[!] No student found with ID '{student_id}'.")
    else:
        s = students[index]
        percent = calculate_percentage(s["present"], s["absent"])
        status = get_status(percent)
        total = s["present"] + s["absent"]

        print("\n--- STUDENT DETAILS ---")
        print(f"  ID         : {s['id']}")
        print(f"  Name       : {s['name']}")
        print(f"  Sessions   : {total}")
        print(f"  Present    : {s['present']}")
        print(f"  Absent     : {s['absent']}")
        print(f"  Percentage : {percent:.1f}%")
        print(f"  Status     : {status}")
        print(f"  Active     : {'Yes' if s['is_active'] else 'No'}")

        # Decision: warn the teacher if the student is below the pass mark
        if percent < MIN_ATTENDANCE_PERCENT and total > 0:
            print(f"\n  [!] WARNING: Below the {MIN_ATTENDANCE_PERCENT}% required.")
        elif total == 0:
            print("\n  [i] No attendance has been recorded yet.")
        else:
            print(f"\n  [OK] Eligible (>= {MIN_ATTENDANCE_PERCENT}%).")


def remove_student():
    """Mark a student as inactive (soft-remove)."""
    show_banner("REMOVE / DEACTIVATE STUDENT")

    if len(students) == 0:
        print("[!] There are no students to remove.")
        return

    student_id = input("Enter Student ID to remove: ").strip().upper()
    index = find_student_index(student_id)

    if index == -1:
        print(f"[!] No student found with ID '{student_id}'.")
        return

    confirm = input(f"Are you sure you want to remove "
                    f"'{students[index]['name']}'? (Y/N): ").strip().upper()

    if confirm == "Y":
        students.pop(index)
        print("[+] Student record removed.")
    else:
        print("[i] Removal cancelled.")


def generate_class_report():
    """Generate an overall classroom attendance report with statistics.
    This is the most analytical function - shows averages, best/worst,
    and how many students are at risk."""
    show_banner("CLASSROOM ATTENDANCE REPORT")

    if len(students) == 0:
        print("[!] No data available - the class is empty.")
        return

    # Variables to collect statistics
    total_present = 0
    total_absent = 0
    at_risk_count = 0
    excellent_count = 0
    best_student = None
    best_percent = -1.0
    worst_student = None
    worst_percent = 101.0

    # Loop through students once and gather all the numbers we need
    for s in students:
        if not s["is_active"]:
            continue

        total_present += s["present"]
        total_absent += s["absent"]
        percent = calculate_percentage(s["present"], s["absent"])

        # Decisions to track best and worst students
        if (s["present"] + s["absent"]) > 0:
            if percent > best_percent:
                best_percent = percent
                best_student = s["name"]
            if percent < worst_percent:
                worst_percent = percent
                worst_student = s["name"]

        # Decisions to count categories
        if percent < MIN_ATTENDANCE_PERCENT and (s["present"] + s["absent"]) > 0:
            at_risk_count += 1
        if percent >= 90:
            excellent_count += 1

    # Compute the class average
    total_records = total_present + total_absent
    if total_records == 0:
        class_average = 0.0
    else:
        class_average = (total_present / total_records) * 100

    # Display the final report
    print(f"  School           : {SCHOOL_NAME}")
    print(f"  Course           : {COURSE_CODE}")
    print(f"  Total Students   : {len(students)}")
    print(f"  Total Sessions Marked (combined) : {total_records}")
    print(f"  Class Average    : {class_average:.1f}%")
    print(f"  Excellent (>=90%) : {excellent_count} student(s)")
    print(f"  At Risk (<{MIN_ATTENDANCE_PERCENT}%)  : {at_risk_count} student(s)")

    if best_student is not None:
        print(f"  Top Attendance   : {best_student} ({best_percent:.1f}%)")
    if worst_student is not None:
        print(f"  Lowest Attendance: {worst_student} ({worst_percent:.1f}%)")

    # Final overall verdict
    if class_average >= 85:
        print("\n  >> Overall Verdict: EXCELLENT class engagement.")
    elif class_average >= MIN_ATTENDANCE_PERCENT:
        print("\n  >> Overall Verdict: Class meets the required attendance.")
    else:
        print("\n  >> Overall Verdict: Class is BELOW the required attendance.")
        print("     Intervention is recommended.")


# -----------------------------------------------------------------------------
# SECTION 5: MENU + MAIN PROGRAM LOOP
# -----------------------------------------------------------------------------

def show_menu():
    """Display the main menu of choices to the user."""
    show_banner("ATTENDANCE TRACKING SYSTEM (ATS)")
    print(f"  {SCHOOL_NAME}")
    print(f"  Course: {COURSE_CODE}\n")
    print("  1. Add New Student")
    print("  2. Mark Attendance (today's session)")
    print("  3. View All Students")
    print("  4. Search a Student")
    print("  5. Remove a Student")
    print("  6. Generate Classroom Report")
    print("  7. Exit")
    print(LINE)


def main():
    """The heart of the program. A while-loop keeps the menu running until
    the user chooses to exit. Each choice is routed to the right function
    using if / elif / else (DECISION STRUCTURES)."""

    print("\nWelcome to the Attendance Tracking System!")
    print("Designed to support SDG 4 - Quality Education.\n")

    running = True   # boolean flag controlling the main loop

    while running:
        show_menu()
        choice = input("Enter your choice (1 - 7): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            view_all_students()
        elif choice == "4":
            search_student()
        elif choice == "5":
            remove_student()
        elif choice == "6":
            generate_class_report()
        elif choice == "7":
            show_banner("THANK YOU FOR USING ATS")
            print("  Goodbye! Keep encouraging student attendance.")
            print("  >> Supporting SDG 4: Quality Education for all <<\n")
            running = False
        else:
            print("[!] Invalid choice. Please enter a number from 1 to 7.")

        if running:
            pause()


# -----------------------------------------------------------------------------
# SECTION 6: PROGRAM ENTRY POINT
# This standard Python idiom makes sure main() only runs when the file is
# executed directly (not when imported as a module).
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    main()
