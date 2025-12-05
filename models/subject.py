#subject.py
class Subject:
    def __init__(self, subject_code, name, credit_hours):
        self.subject_code = subject_code.strip()
        self.name = name.strip()
        self.credit_hours = int(credit_hours)

    def __str__(self):
        return f"{self.subject_code} | {self.name} | {self.credit_hours}"

    def parse_line(self, line):
        parts = [p.strip() for p in line.split('|')]

        if len(parts) < 3:
            raise ValueError("Bad subject line: " + line)

        self.subject_code = parts[0]
        self.name = parts[1]
        self.credit_hours = int(parts[2])

        return self
