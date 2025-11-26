class StudentGradeTracker:
    def __init__(self):
        self.students = []

    def add_student(self, name, grade):
        self.students[name] = grade 

    def remove_student(self, name):
        if name in self.students:
            del self.students[name]
        else:
            print("Student not found.")

    def calculate_average(self):
        if not self.students:
            return 0
        return sum(self.students.value()) / len(self.students)
    
    def display_grades(self):
        if not self.students:
            print("No students found.")
        else:
            for name, grade in self.students.items():
                print(f"{name}: {grade}")


def main():
    tracker = StudentGradeTracker()
    while True:
        print("\n1. Add Student")
        print("2. Remove Student")
        print("3. Calculate Average Grade")
        print("4. Display Grades")
        print("5. EXIT")

        option = input("Choose your option: ")

        if option == "1":
            name = input("Enter student name: ")
            grade = int(input("Enter student grade: "))
            tracker.add_student(name, grade)

        elif option == "2":
            name = input("Enter student name to remove: ")
            tracker.remove_student(name)

        elif option == "3":
            tracker.calculate_average()
            print(f"Average grade: {sum}")

        elif option == "4":
            tracker.display_grades()

        elif option == "5":
            print("Thank you for using Student Grade Tracker")
            break

        else:
            print("Invalid option, Choose a different option.")


if __name__ == "__main__":
    main()