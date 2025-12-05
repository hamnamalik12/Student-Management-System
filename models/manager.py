import os
from models.student import Student
from models.subject import Subject
from models.record import Record

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')

def ensure_data_files():
    os.makedirs(DATA_DIR, exist_ok=True)
    for fname in ('students.txt', 'subjects.txt', 'enrollments.txt', 'records.txt'):
        path = os.path.join(DATA_DIR, fname)
        if not os.path.exists(path):
            open(path, 'a', encoding='utf-8').close()

class SystemManager:
    def __init__(self):
        ensure_data_files()
        self.student_order = []       # preserve order
        self.students = {}            # student_id -> Student
        self.subjects = {}            # subject_code -> Subject
        self.enrollments = {}         # student_id -> set(subject_code)
        self.records = {}             # (student_id, subject_code) -> Record
        self.load_all()

    # ---------- Load / Save ----------
    def load_all(self):
        self.load_students()
        self.load_subjects()
        self.load_enrollments()
        self.load_records()

    def load_students(self):
        self.students.clear()
        self.student_order.clear()
        path = os.path.join(DATA_DIR, 'students.txt')
        with open(path, encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    s = Student('', '', '').parse_line(line)
                    self.students[s.student_id] = s
                    self.student_order.append(s.student_id)
                except Exception as e:
                    print("Skipping student line:", line, e)

    def save_students(self):
        path = os.path.join(DATA_DIR, 'students.txt')
        with open(path, 'w', encoding='utf-8') as f:
            for sid in self.student_order:
                f.write(str(self.students[sid]) + "\n")

    def load_subjects(self):
        self.subjects.clear()
        path = os.path.join(DATA_DIR, 'subjects.txt')
        with open(path, encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    sub = Subject('', '', 0).parse_line(line)
                    self.subjects[sub.subject_code] = sub
                except Exception as e:
                    print("Skipping subject line:", line, e)

    def save_subjects(self):
        path = os.path.join(DATA_DIR, 'subjects.txt')
        with open(path, 'w', encoding='utf-8') as f:
            for sub in self.subjects.values():
                f.write(str(sub) + "\n")

    def load_enrollments(self):
        self.enrollments.clear()
        path = os.path.join(DATA_DIR, 'enrollments.txt')
        with open(path, encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = [p.strip() for p in line.split('|')]
                if len(parts) < 2:
                    continue
                sid, scode = parts
                self.enrollments.setdefault(sid, set()).add(scode)

    def save_enrollments(self):
        path = os.path.join(DATA_DIR, 'enrollments.txt')
        with open(path, 'w', encoding='utf-8') as f:
            for sid, subjects in self.enrollments.items():
                for scode in subjects:
                    f.write(f"{sid} | {scode}\n")

    def load_records(self):
        self.records.clear()
        path = os.path.join(DATA_DIR, 'records.txt')
        with open(path, encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = Record('', '').parse_line(line)
                    self.records[(r.student_id, r.subject_code)] = r
                except Exception as e:
                    print("Skipping record line:", line, e)

    def save_records(self):
        path = os.path.join(DATA_DIR, 'records.txt')
        with open(path, 'w', encoding='utf-8') as f:
            for r in self.records.values():
                f.write(str(r) + "\n")

    def save_all(self):
        self.save_students()
        self.save_subjects()
        self.save_enrollments()
        self.save_records()

    # ---------- Operations ----------
    def add_student(self, student_id, name, section):
        if student_id in self.students:
            raise ValueError("Student ID already exists.")
        s = Student(student_id, name, section)
        self.students[student_id] = s
        self.student_order.append(student_id)
        self.enrollments.setdefault(student_id, set())
        self.save_students()
        self.save_enrollments()

    def add_subject(self, code, name, credit_hours):
        if code in self.subjects:
            raise ValueError("Subject code already exists.")
        self.subjects[code] = Subject(code, name, credit_hours)
        self.save_subjects()

    def enroll_student(self, student_id, subject_code):
        if student_id not in self.students:
            raise ValueError("Unknown student id.")
        if subject_code not in self.subjects:
            raise ValueError("Unknown subject code.")
        self.enrollments.setdefault(student_id, set()).add(subject_code)
        key = (student_id, subject_code)
        if key not in self.records:
            self.records[key] = Record(student_id, subject_code)
        self.save_enrollments()
        self.save_records()

    def add_grade(self, student_id, subject_code, grade):
        key = (student_id, subject_code)
        if key not in self.records:
            raise ValueError("Record not found. Enroll the student first.")
        self.records[key].add_grade(grade)
        self.save_records()

    def mark_attendance(self, student_id, subject_code, present: bool):
        key = (student_id, subject_code)
        if key not in self.records:
            raise ValueError("Student not enrolled in subject.")
        self.records[key].mark_attendance(present)
        self.save_records()

    # ---------- Reporting ----------
    def get_student_report(self, student_id):
        if student_id not in self.students:
            raise ValueError("Unknown student id.")
        student = self.students[student_id]
        subs = sorted(list(self.enrollments.get(student_id, [])))
        lines = [f"Student: {student.name} ({student.student_id}) - {student.section}"]
        if not subs:
            lines.append("No subjects enrolled.")
            return "\n".join(lines)
        for sc in subs:
            sub = self.subjects.get(sc)
            rec = self.records.get((student_id, sc))
            lines.append("-" * 40)
            lines.append(f"{sc} - {sub.name if sub else 'Unknown subject'} (Credits: {sub.credit_hours if sub else 'N/A'})")
            if rec:
                avg = rec.average_grade()
                avg_str = f"{avg:.2f}" if avg is not None else "No grades yet"
                lines.append(f"Grades: {rec.grades} | Average: {avg_str}")
                lines.append(f"Attendance: {rec.present_count}/{rec.total_classes} ({rec.attendance_percentage():.2f}%)")
            else:
                lines.append("No record found.")
        return "\n".join(lines)

    def list_all_students(self):
        return [str(self.students[sid]) for sid in self.student_order]
