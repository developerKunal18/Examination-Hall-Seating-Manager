Examination Hall Seating Manager

Project Description

The Examination Hall Seating Manager is a Python-based application designed to organize examination schedules and manage student seating arrangements.

It helps schools and colleges register students, create examination halls, schedule examinations, allocate seats automatically, and maintain examination seating records.

Features

* Student registration.
* Examination hall management.
* Hall capacity management.
* Examination scheduling.
* Automatic seat allocation.
* Unique seat number generation.
* Duplicate roll number prevention.
* Hall booking conflict prevention.
* Department-wise and semester-wise student allocation.
* Student-wise seating details.
* Hall-wise seating plans.
* Examination-wise seating reports.
* Student search functionality.
* Examination allocation cancellation.
* Examination summary.
* CSV seating plan export.
* JSON-based data storage.

Technologies Used

* Python
* JSON
* CSV
* Object-Oriented Programming
* File Handling
* DateTime
* UUID
* Input Validation

Project Structure

Examination_Hall_Seating_Manager/
│
├── main.py
├── seating_manager.py
├── storage.py
├── validators.py
│
├── data/
│   └── .gitkeep
│
├── exports/
│   └── .gitkeep
│
├── requirements.txt
├── .gitignore
└── README.md

Installation

Step 1: Clone the repository

git clone https://github.com/YOUR_USERNAME/Examination_Hall_Seating_Manager.git

Step 2: Open the project directory

cd Day416_Examination_Hall_Seating_Manager

Step 3: Create a virtual environment (optional)

python -m venv venv

Step 4: Activate the virtual environment

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

Step 5: Run the application

python main.py

No external Python packages are required.

Application Workflow

1. Register students using unique roll numbers.
2. Add examination halls and their seating capacities.
3. Schedule examinations with subject, department, semester, date, and time.
4. Select an examination and an available hall.
5. Enter student roll numbers.
6. Allow the application to allocate seats automatically.
7. View examination-wise seating arrangements.
8. View hall-wise seating plans.
9. Search for individual student seating details.
10. Export the seating plan to CSV.

Example

Student Records

Roll Number	Student Name	Department	Semester
101	Amit Patil	Computer	1
102	Rahul Sharma	Computer	1
103	Priya Shah	Computer	1

Examination Hall

Field	Value
Hall ID	HALL01
Hall Name	Main Examination Hall
Building	Building A
Capacity	40

Examination

Field	Value
Exam ID	EXAM01
Subject	Programming in Python
Department	Computer
Semester	1
Exam Date	2026-12-20
Start Time	10:00
End Time	13:00

Sample Seating Allocation

Roll Number	Student Name	Hall	Seat
101	Amit Patil	Main Examination Hall	S001
102	Rahul Sharma	Main Examination Hall	S002
103	Priya Shah	Main Examination Hall	S003

Important Rules

* Each student must have a unique roll number.
* Each hall must have a unique hall ID.
* Each examination must have a unique examination ID.
* Students must belong to the examination’s department and semester.
* A student cannot receive two allocations for the same examination.
* Hall capacity cannot be exceeded.
* A hall cannot be booked for overlapping examinations.
* Examination dates cannot be in the past.
* Seat numbers are generated automatically.
* All allocations for an examination can be cancelled together.

Data Storage

Application records are stored in:

data/examination_data.json

Generated seating reports are stored in:

exports/examination_seating_plan.csv

Personal examination records and generated CSV files are excluded from Git.

Future Improvements

* Add a Tkinter graphical interface.
* Add MySQL database integration.
* Generate printable PDF seating plans.
* Add QR code-based student identification.
* Add examination timetable management.
* Add student ID card scanning.
* Add department-wise dashboards.
* Add separate administrator and examination staff accounts.
* Add automatic seating arrangements with alternate seat patterns.
* Develop a Django-based examination management portal.

Learning Outcomes

This project demonstrates:

* Python classes and objects.
* Modular programming.
* JSON data storage.
* CSV report generation.
* CRUD operations.
* Date and time validation.
* Automatic seat allocation.
* Searching and filtering.
* Capacity management.
* Conflict detection.
* UUID generation.
* Exception handling.
