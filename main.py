from seating_manager import SeatingManager

manager = SeatingManager()


def line():
    print("-" * 65)


def show_menu():
    line()
    print("          EXAMINATION HALL SEATING MANAGER")
    line()
    print("1.  Register Student")
    print("2.  Add Examination Hall")
    print("3.  Schedule Examination")
    print("4.  View Students")
    print("5.  View Examination Halls")
    print("6.  View Examinations")
    print("7.  Allocate Examination Seats")
    print("8.  View Examination Seating Plan")
    print("9.  View Hall Seating Plan")
    print("10. Search Student")
    print("11. View Student Examination Details")
    print("12. Cancel Examination Allocations")
    print("13. Examination Summary")
    print("14. Export Seating Plan to CSV")
    print("0.  Exit")
    line()


def register_student():
    print("\nREGISTER STUDENT")

    student = manager.add_student(
        input("Roll Number: "),
        input("Student Name: "),
        input("Department: "),
        input("Semester: ")
    )

    print(f"\nStudent {student['name']} registered successfully.")


def add_hall():
    print("\nADD EXAMINATION HALL")

    hall = manager.add_hall(
        input("Hall ID: "),
        input("Hall Name: "),
        input("Building: "),
        input("Seating Capacity: ")
    )

    print(f"\nHall '{hall['hall_name']}' added successfully.")


def schedule_exam():
    print("\nSCHEDULE EXAMINATION")

    exam = manager.add_exam(
        input("Exam ID: "),
        input("Subject: "),
        input("Department: "),
        input("Semester: "),
        input("Exam Date (YYYY-MM-DD): "),
        input("Start Time (HH:MM): "),
        input("End Time (HH:MM): ")
    )

    print(f"\nExamination '{exam['subject']}' scheduled successfully.")


def view_students():
    print("\nREGISTERED STUDENTS")
    line()

    if not manager.data["students"]:
        print("No students registered.")
        return

    for student in manager.data["students"]:
        print(f"Roll Number: {student['roll_number']}")
        print(f"Name: {student['name']}")
        print(f"Department: {student['department']}")
        print(f"Semester: {student['semester']}")
        line()


def view_halls():
    print("\nEXAMINATION HALLS")
    line()

    if not manager.data["halls"]:
        print("No halls registered.")
        return

    for hall in manager.data["halls"]:
        print(f"Hall ID: {hall['hall_id']}")
        print(f"Hall Name: {hall['hall_name']}")
        print(f"Building: {hall['building']}")
        print(f"Capacity: {hall['capacity']} seats")
        line()


def view_exams():
    print("\nSCHEDULED EXAMINATIONS")
    line()

    if not manager.data["exams"]:
        print("No examinations scheduled.")
        return

    for exam in manager.data["exams"]:
        print(f"Exam ID: {exam['exam_id']}")
        print(f"Subject: {exam['subject']}")
        print(f"Department: {exam['department']}")
        print(f"Semester: {exam['semester']}")
        print(f"Date: {exam['exam_date']}")
        print(f"Time: {exam['start_time']} - {exam['end_time']}")
        print(
            f"Allocated Students: "
            f"{len(manager.get_exam_allocations(exam['exam_id']))}"
        )
        line()


def allocate_seats():
    print("\nALLOCATE EXAMINATION SEATS")

    exam_id = input("Exam ID: ")
    hall_id = input("Hall ID: ")

    print("Enter student roll numbers separated by commas.")
    roll_numbers = input("Roll Numbers: ").split(",")

    allocations = manager.allocate_seats(
        exam_id,
        hall_id,
        roll_numbers
    )

    print("\nSeats allocated successfully!")
    line()

    for allocation in allocations:
        print(
            f"{allocation['roll_number']} - "
            f"{allocation['student_name']} - "
            f"Seat {allocation['seat_number']}"
        )

    line()


def view_exam_seating():
    exam_id = input("Enter Exam ID: ")
    exam = manager.get_exam(exam_id)

    if not exam:
        raise ValueError("Examination not found.")

    allocations = manager.get_exam_allocations(exam_id)

    print(f"\nSEATING PLAN: {exam['subject']}")
    print(f"Date: {exam['exam_date']}")
    print(f"Time: {exam['start_time']} - {exam['end_time']}")
    line()

    if not allocations:
        print("No seats allocated for this examination.")
        return

    for allocation in allocations:
        print(
            f"{allocation['roll_number']} | "
            f"{allocation['student_name']} | "
            f"{allocation['hall_name']} | "
            f"{allocation['seat_number']}"
        )

    line()


def view_hall_plan():
    exam_id = input("Enter Exam ID: ")
    hall_id = input("Enter Hall ID: ")

    allocations = manager.get_hall_seating_plan(
        exam_id, hall_id
    )

    exam = manager.get_exam(exam_id)
    hall = manager.get_hall(hall_id)

    if not exam:
        raise ValueError("Examination not found.")

    if not hall:
        raise ValueError("Hall not found.")

    print(f"\nHALL SEATING PLAN: {hall['hall_name']}")
    print(f"Subject: {exam['subject']}")
    print(f"Date: {exam['exam_date']}")
    line()

    if not allocations:
        print("No students allocated to this hall.")
        return

    for allocation in allocations:
        print(
            f"Seat {allocation['seat_number']} | "
            f"{allocation['roll_number']} | "
            f"{allocation['student_name']}"
        )

    print(f"\nOccupied Seats: {len(allocations)}")
    print(f"Hall Capacity: {hall['capacity']}")
    print(f"Available Seats: {hall['capacity'] - len(allocations)}")
    line()


def search_student():
    keyword = input("Enter roll number, name, or department: ")

    results = manager.search_students(keyword)

    print("\nSEARCH RESULTS")
    line()

    if not results:
        print("No matching students found.")
        return

    for student in results:
        print(f"Roll Number: {student['roll_number']}")
        print(f"Name: {student['name']}")
        print(f"Department: {student['department']}")
        print(f"Semester: {student['semester']}")
        line()


def student_details():
    roll_number = input("Enter Student Roll Number: ")

    student = manager.get_student(roll_number)

    if not student:
        raise ValueError("Student not found.")

    allocations = manager.get_student_allocation(roll_number)

    print("\nSTUDENT EXAMINATION DETAILS")
    line()

    print(f"Roll Number: {student['roll_number']}")
    print(f"Name: {student['name']}")
    print(f"Department: {student['department']}")
    print(f"Semester: {student['semester']}")

    line()

    if not allocations:
        print("No examination seats allocated.")
        return

    for allocation in allocations:
        print(f"Subject: {allocation['subject']}")
        print(f"Exam Date: {allocation['exam_date']}")
        print(
            f"Time: {allocation['start_time']} - "
            f"{allocation['end_time']}"
        )
        print(f"Hall: {allocation['hall_name']}")
        print(f"Seat: {allocation['seat_number']}")
        line()


def cancel_allocations():
    exam_id = input("Enter Exam ID: ")

    confirm = input(
        "Are you sure you want to cancel all its allocations? (yes/no): "
    ).strip().lower()

    if confirm == "yes":
        removed = manager.cancel_exam_allocations(exam_id)
        print(f"{removed} seat allocation(s) cancelled.")
    else:
        print("Cancellation aborted.")


def examination_summary():
    summary = manager.get_summary()

    print("\nEXAMINATION SUMMARY")
    line()

    print(f"Total Students: {summary['total_students']}")
    print(f"Total Halls: {summary['total_halls']}")
    print(f"Total Examinations: {summary['total_exams']}")
    print(f"Total Seat Allocations: {summary['total_allocations']}")

    line()


def export_seating_plan():
    path = manager.export_allocations()
    print(f"Seating plan exported successfully: {path}")


def main():
    actions = {
        "1": register_student,
        "2": add_hall,
        "3": schedule_exam,
        "4": view_students,
        "5": view_halls,
        "6": view_exams,
        "7": allocate_seats,
        "8": view_exam_seating,
        "9": view_hall_plan,
        "10": search_student,
        "11": student_details,
        "12": cancel_allocations,
        "13": examination_summary,
        "14": export_seating_plan
    }

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("\nThank you for using Examination Hall Seating Manager!")
            break

        action = actions.get(choice)

        if action:
            try:
                action()
            except ValueError as error:
                print(f"\nError: {error}")
            except OSError as error:
                print(f"\nFile operation error: {error}")
        else:
            print("\nInvalid choice. Please try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
