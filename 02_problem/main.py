class Student:
    def __init__(self, mame, id, marks):
        self.name = mame
        self.id = id
        self.marks = marks

    def calculate_percentage(self):
        total_marks = sum(self.marks)
        percentage = (total_marks / len(self.marks)) * 100
        return percentage
    def display_details(self):
        print(f"Student ID: {self.id}")
        print(f"Student Name: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"Percentage: {self.calculate_percentage():.2f}%")

class StudentReport:
    def __init__(self, student):
        self.student = student

    def generate_report(self):
        report = f"Student ID: {self.student.id}\n"
        report += f"Student Name: {self.student.name}\n"
        report += f"Marks: {self.student.marks}\n"
        report += f"Percentage: {self.student.calculate_percentage():.2f}%\n"
        return report

student1 = Student("Alice", 1, [85, 90, 78])
student2 = Student("Bob", 2, [92, 88, 95])
student3 = Student("Charlie", 3, [75, 80, 70])
students = [student1, student2, student3]

print(StudentReport(student1).generate_report())
print(StudentReport(student2).generate_report())
print(StudentReport(student3).generate_report())



