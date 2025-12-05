# models/student.py
class Student:
    def __init__(self, student_id, name, section):
        self.student_id = student_id.strip()
        self.name = name.strip()
        self.section = section.strip()
        self.subjects = []     # NEW: subjects the student is enrolled in

    def __str__(self):
        return f"{self.student_id} | {self.name} | {self.section}"

    # This replaces @classmethod from_line
    def parse_line(self, line):
        parts = [p.strip() for p in line.split('|')]

        if len(parts) < 3:
            raise ValueError("Bad student line: " + line)

        self.student_id = parts[0]
        self.name = parts[1]
        self.section = parts[2]

        return self
