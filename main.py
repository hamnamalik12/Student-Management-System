# main.py
from models.manager import SystemManager

def main_menu():
    sm = SystemManager()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Add Subject")
        print("3. Enroll Student")
        print("4. Add Grade")
        print("5. Mark Attendance")
        print("6. View Student Report")
        print("7. View All Students")
        print("8. Exit")
        choice = input("Choose: ").strip()

        try:
            if choice == '1':
                sid = input("Student ID: ").strip()
                name = input("Name: ").strip()
                section = input("Section/Batch: ").strip()
                sm.add_student(sid, name, section)
                print("Student added.")

            elif choice == '2':
                code = input("Subject code: ").strip()
                name = input("Subject name: ").strip()
                credits = input("Credit hours: ").strip()
                sm.add_subject(code, name, credits)
                print("Subject added.")

            elif choice == '3':
                sid = input("Student ID: ").strip()
                code = input("Subject code: ").strip()
                sm.enroll_student(sid, code)
                print("Enrolled.")

            elif choice == '4':
                sid = input("Student ID: ").strip()
                code = input("Subject code: ").strip()
                grade = input("Grade (A, B+, B, C+, C, D, F): ").strip().upper()
                sm.add_grade(sid, code, grade)
                print("Grade added.")

            elif choice == '5':
                sid = input("Student ID: ").strip()
                code = input("Subject code: ").strip()
                p = input("Present? (y/n): ").strip().lower()
                sm.mark_attendance(sid, code, p == 'y')
                print("Attendance marked.")

            elif choice == '6':
                sid = input("Student ID: ").strip()
                report = sm.get_student_report(sid)
                print("\n--- Student Report ---")
                print(report)

            elif choice == '7':
                print("\n--- All Students ---")
                for line in sm.list_all_students():
                    print(line)

            elif choice == '8':
                print("Goodbye.")
                break

            else:
                print("Invalid choice.")

        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main_menu()
