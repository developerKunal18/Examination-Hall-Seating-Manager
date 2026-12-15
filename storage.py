import json
from pathlib import Path


class Storage:
    def __init__(self):
        self.data_dir = Path(__file__).parent / "data"
        self.data_dir.mkdir(exist_ok=True)

        self.file_path = self.data_dir / "examination_data.json"

        if not self.file_path.exists():
            self.save({
                "students": [],
                "halls": [],
                "exams": [],
                "allocations": []
            })

    def load(self):
        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError("Invalid examination data format.")

            for key in (
                "students", "halls", "exams", "allocations"
            ):
                data.setdefault(key, [])

                if not isinstance(data[key], list):
                    raise ValueError(f"Invalid {key} records.")

            return data

        except json.JSONDecodeError:
            raise ValueError(
                "Examination data file is corrupted. "
                "Restore a valid backup before continuing."
            )

    def save(self, data):
        temporary_file = self.file_path.with_suffix(".tmp")

        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        temporary_file.replace(self.file_path)
