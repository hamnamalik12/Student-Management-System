#record.py
class Record:
    # Custom mapping for letter grades
    GRADE_POINTS = {
        'A': 4.0,
        'B+': 3.5,
        'B': 3.0,
        'C+': 2.5,
        'C': 2.0,
        'D': 1.5,
        'F': 0.0
    }

    def __init__(self, student_id, subject_code, grades=None, present_count=0, total_classes=0):
        self.student_id = student_id
        self.subject_code = subject_code
        self.grades = grades if grades is not None else []  # list of letters
        self.present_count = present_count
        self.total_classes = total_classes

    # ---------------- Grades ----------------
    def add_grade(self, grade):
        grade = grade.upper().strip()
        if grade not in self.GRADE_POINTS:
            print("Invalid grade! Use: " + ", ".join(self.GRADE_POINTS.keys()))
            return
        self.grades.append(grade)

    def average_grade(self):
        if not self.grades:
            return None
        total_points = sum(self.GRADE_POINTS[g] for g in self.grades)
        return total_points / len(self.grades)

    # ---------------- Attendance ----------------
    def mark_attendance(self, present):
        self.total_classes += 1
        if present:
            self.present_count += 1

    def attendance_percentage(self):
        if self.total_classes == 0:
            return 0.0
        return (self.present_count / self.total_classes) * 100

    # ---------------- Parse line from file ----------------
    def parse_line(self, line):
        parts = [p.strip() for p in line.split('|')]
        self.student_id = parts[0]
        self.subject_code = parts[1]

        grades_raw = parts[2].replace("grades=", "")
        att_raw = parts[3].replace("attendance=", "")

        # convert string list to list of grades
        self.grades = [g.strip().upper() for g in eval(grades_raw)]

        present, total = att_raw.split("/")
        self.present_count = int(present)
        self.total_classes = int(total)

        return self

    # ---------------- Save to line ----------------
    def to_line(self):
        return f"{self.student_id} | {self.subject_code} | grades={self.grades} | attendance={self.present_count}/{self.total_classes}"

    def __str__(self):
        return self.to_line()
