#add in setting.py
def check_hall_availability(self, exam, hall):
    new_start = datetime.strptime(exam["start_time"], "%H:%M")
    new_end = datetime.strptime(exam["end_time"], "%H:%M")

    for allocation in self.data["allocations"]:
        if allocation["hall_id"] != hall["hall_id"]:
            continue

        if allocation["exam_date"] != exam["exam_date"]:
            continue

        if allocation["exam_id"] == exam["exam_id"]:
            continue

        existing_start = datetime.strptime(
            allocation["start_time"], "%H:%M"
        )
        existing_end = datetime.strptime(
            allocation["end_time"], "%H:%M"
        )

        if new_start < existing_end and new_end > existing_start:
            raise ValueError(
                f"Hall is already booked for exam "
                f"{allocation['exam_id']} during this time."
            )
