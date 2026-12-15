import csv
from pathlib import Path
from uuid import uuid4
from datetime import date, datetime

from storage import Storage
from validators import (
    required_text,
    positive_int,
    valid_date,
    valid_time
)


class SeatingManager:
    def __init__(self):
        self.storage = Storage()
        self.data = self.storage.load()

    def save(self):
        self.storage.save(self.data)

    def get_student(self, roll_number):
        roll_number = roll_number.strip().upper()

        return next(
            (
                student for student in self.data["students"]
                if student["roll_number"] == roll_number
            ),
            None
        )

    def get_hall(self, hall_id):
        hall_id = hall_id.strip().upper()

        return next(
            (
                hall for hall in self.data["halls"]
                if hall["hall_id"] == hall_id
            ),
            None
        )

    def get_exam(self, exam_id):
        exam_id = exam_id.strip().upper()

        return next(
            (
                exam for exam in self.data["exams"]
                if exam["exam_id"] == exam_id
            ),
            None
        )

    def get_allocation(self, allocation_id):
        allocation_id = allocation_id.strip().upper()

        return next(
            (
                allocation for allocation in self.data["allocations"]
                if allocation["allocation_id"] == allocation_id
            ),
            None
        )

    def add_student(self, roll_number, name, department, semester):
        roll_number = required_text(
            roll_number, "Roll number"
        ).upper()

        if self.get_student(roll_number):
            raise ValueError("Roll number already exists.")

        student = {
            "roll_number": roll_number,
            "name": required_text(name, "Student name"),
            "department": required_text(department, "Department"),
            "semester": required_text(semester, "Semester")
        }

        self.data["students"].append(student)
        self.save()

        return student

    def add_hall(self, hall_id, hall_name, building, capacity):
        hall_id = required_text(hall_id, "Hall ID").upper()

        if self.get_hall(hall_id):
            raise ValueError("Hall ID already exists.")

        hall = {
            "hall_id": hall_id,
            "hall_name": required_text(hall_name, "Hall name"),
            "building": required_text(building, "Building"),
            "capacity": positive_int(capacity, "Capacity")
        }

        self.data["halls"].append(hall)
        self.save()

        return hall

    def add_exam(self, exam_id, subject, department,
                 semester, exam_date, start_time, end_time):

        exam_id = required_text(exam_id, "Exam ID").upper()

        if self.get_exam(exam_id):
            raise ValueError("Exam ID already exists.")

        exam_date = valid_date(exam_date, "Exam date")
        start_time = valid_time(start_time, "Start time")
        end_time = valid_time(end_time, "End time")

        start = datetime.strptime(start_time, "%H:%M")
        end = datetime.strptime(end_time, "%H:%M")

        if end <= start:
            raise ValueError("End time must be after start time.")

        if date.fromisoformat(exam_date) < date.today():
            raise ValueError("Exam date cannot be in the past.")

        exam = {
            "exam_id": exam_id,
            "subject": required_text(subject, "Subject"),
            "department": required_text(department, "Department"),
            "semester": required_text(semester, "Semester"),
            "exam_date": exam_date,
            "start_time": start_time,
            "end_time": end_time
        }

        self.data["exams"].append(exam)
        self.save()

        return exam

    def get_exam_allocations(self, exam_id):
        exam_id = exam_id.strip().upper()

        return [
            allocation for allocation in self.data["allocations"]
            if allocation["exam_id"] == exam_id
        ]

    def get_hall_allocations(self, exam_id, hall_id):
        exam_id = exam_id.strip().upper()
        hall_id = hall_id.strip().upper()

        return [
            allocation for allocation in self.data["allocations"]
            if allocation["exam_id"] == exam_id
            and allocation["hall_id"] == hall_id
        ]

    def check_hall_availability(self, exam, hall):
        new_start = datetime.strptime(
            exam["start_time"], "%H:%M"
        )
        new_end = datetime.strptime(
            exam["end_time"], "%H:%M"
        )

        for allocation in self.data["allocations"]:
            if allocation["hall_id"] != hall["hall_id"]:
                continue

            if allocation["exam_date"] != exam["exam_date"]:
                continue

            existing_start = datetime.strptime(
                allocation["start_time"], "%H:%M"
            )
            existing_end = datetime.strptime(
                allocation["end_time"], "%H:%M"
            )

            overlaps = (
                new_start < existing_end
                and new_end > existing_start
            )

            if overlaps:
                raise ValueError(
                    f"Hall is already booked for exam "
                    f"{allocation['exam_id']} during this time."
                )

    def allocate_seats(self, exam_id, hall_id, roll_numbers):
        exam = self.get_exam(exam_id)
        hall = self.get_hall(hall_id)

        if not exam:
            raise ValueError("Examination not found.")

        if not hall:
            raise ValueError("Hall not found.")

        if date.fromisoformat(exam["exam_date"]) < date.today():
            raise ValueError("Cannot allocate seats for a past examination.")

        if not roll_numbers:
            raise ValueError("At least one student is required.")

        students = []
        seen = set()

        for roll_number in roll_numbers:
            roll_number = required_text(
                roll_number, "Roll number"
            ).upper()

            if roll_number in seen:
                raise ValueError(
                    f"Duplicate roll number: {roll_number}"
                )

            seen.add(roll_number)

            student = self.get_student(roll_number)

            if not student:
                raise ValueError(
                    f"Student {roll_number} is not registered."
                )

            if (
                student["department"] != exam["department"]
                or student["semester"] != exam["semester"]
            ):
                raise ValueError(
                    f"{roll_number} does not belong to the "
                    "exam department and semester."
                )

            already_allocated = any(
                allocation["exam_id"] == exam["exam_id"]
                and allocation["roll_number"] == roll_number
                for allocation in self.data["allocations"]
            )

            if already_allocated:
                raise ValueError(
                    f"{roll_number} already has a seat for this exam."
                )

            students.append(student)

        existing = self.get_hall_allocations(
            exam["exam_id"], hall["hall_id"]
        )

        available = hall["capacity"] - len(existing)

        if len(students) > available:
            raise ValueError(
                f"Insufficient seats. Available seats: {available}"
            )

        self.check_hall_availability(exam, hall)

        allocations = []

        for index, student in enumerate(students, start=1):
            allocation = {
                "allocation_id": str(uuid4())[:8].upper(),
                "exam_id": exam["exam_id"],
                "subject": exam["subject"],
                "exam_date": exam["exam_date"],
                "start_time": exam["start_time"],
                "end_time": exam["end_time"],
                "hall_id": hall["hall_id"],
                "hall_name": hall["hall_name"],
                "seat_number": f"S{len(existing) + index:03d}",
                "roll_number": student["roll_number"],
                "student_name": student["name"],
                "department": student["department"],
                "semester": student["semester"]
            }

            allocations.append(allocation)

        self.data["allocations"].extend(allocations)
        self.save()

        return allocations

    def search_students(self, keyword):
        keyword = keyword.strip().lower()

        return [
            student for student in self.data["students"]
            if keyword in student["roll_number"].lower()
            or keyword in student["name"].lower()
            or keyword in student["department"].lower()
        ]

    def get_student_allocation(self, roll_number):
        roll_number = roll_number.strip().upper()

        return [
            allocation for allocation in self.data["allocations"]
            if allocation["roll_number"] == roll_number
        ]

    def get_hall_seating_plan(self, exam_id, hall_id):
        return self.get_hall_allocations(exam_id, hall_id)

    def cancel_exam_allocations(self, exam_id):
        exam = self.get_exam(exam_id)

        if not exam:
            raise ValueError("Examination not found.")

        if date.fromisoformat(exam["exam_date"]) < date.today():
            raise ValueError("Past examination allocations cannot be cancelled.")

        before = len(self.data["allocations"])

        self.data["allocations"] = [
            allocation for allocation in self.data["allocations"]
            if allocation["exam_id"] != exam["exam_id"]
        ]

        removed = before - len(self.data["allocations"])
        self.save()

        return removed

    def get_summary(self):
        return {
            "total_students": len(self.data["students"]),
            "total_halls": len(self.data["halls"]),
            "total_exams": len(self.data["exams"]),
            "total_allocations": len(self.data["allocations"]),
            "remaining_seats": sum(
                hall["capacity"] for hall in self.data["halls"]
            ) - self._occupied_seats()
        }

    def _occupied_seats(self):
        occupied = 0

        for exam in self.data["exams"]:
            for hall in self.data["halls"]:
                occupied += len(
                    self.get_hall_allocations(
                        exam["exam_id"], hall["hall_id"]
                    )
                )

        return occupied

    def export_allocations(self):
        export_dir = Path(__file__).parent / "exports"
        export_dir.mkdir(exist_ok=True)

        file_path = export_dir / "examination_seating_plan.csv"

        fields = [
            "allocation_id", "exam_id", "subject",
            "exam_date", "start_time", "end_time",
            "hall_id", "hall_name", "seat_number",
            "roll_number", "student_name",
            "department", "semester"
        ]

        with file_path.open(
            "w", newline="", encoding="utf-8-sig"
        ) as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for allocation in self.data["allocations"]:
                writer.writerow({
                    field: allocation.get(field, "")
                    for field in fields
                })

        return file_path
