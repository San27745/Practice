import grade
import threading
import time
from datetime import date


# Q1: Create Student class with constructor

class Student:

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.__marks = 0
        self.set_marks(marks)
        self.admission_date = date.today()


    # Q3: Getter method

    def get_marks(self):
        return self.__marks


    # Q3: Setter method

    def set_marks(self, marks):
        if not isinstance(marks, (int, float)):
            raise ValueError("Marks must be numeric")

        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")

        self.__marks = marks


    # Q4: Calculate grade using method

    def calculate_grade(self):
        return grade.calculate_grade(self.__marks)


    # Display student details

    def display(self):
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.get_marks())
        print("Grade:", self.calculate_grade())
        print("Admission Date:", self.admission_date)


# Q9: Inheritance and Method Overriding

class MeritStudent(Student):

    def calculate_grade(self):
        marks = min(self.get_marks() + 5, 100)
        return grade.calculate_grade(marks)


# Q5: Department container class

class Department:

    def __init__(self, dept_name):
        self.dept_name = dept_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print("\nDepartment:", self.dept_name)

        for student in self.students:
            student.display()
            print("------------------")


# Q6: Exception Handling

try:
    s1 = Student(101, "Ayush", 85)
    s2 = MeritStudent(102, "Rahul", 70)

    s3 = Student(103, "Priya", 120)

except ValueError as e:
    print("Error:", e)


# Q2: Create objects and display details

s1 = Student(101, "Ayush", 85)
s2 = MeritStudent(102, "Rahul", 70)

print("\nStudent Details")
s1.display()

print("\nMerit Student Details")
s2.display()


# Q5: Store multiple students

dept = Department("Computer Science")

dept.add_student(s1)
dept.add_student(s2)

dept.display_students()


# Q7: Datetime module is used above
# to store admission date.


# Q8: Thread for report generation

def generate_report():
    print("\nReport generation started...")
    time.sleep(2)
    dept.display_students()
    print("Report generated successfully!")


t1 = threading.Thread(target=generate_report)

t1.start()

t1.join()

print("Main program completed")