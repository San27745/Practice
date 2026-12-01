# def prime(n):
#     if n<2:
#         return False
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# print(prime(7))

# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact
# print(factorial(7))

# def palindrome(str):
#     if str==str[::-1]:
#         return True
#     else:
#         return False
# print(palindrome("madam"))

# def palindrome(n):
#     original=n
#     rev=0
#     while n>0:
#         digit=n%10
#         rev=rev*10+digit
#         n=n//10
#     return rev==original
# print(palindrome(12))

# l=[10,20,60,30,40]
# n=(lambda x:max(x))(l)
# print(n)

# class A:
#     def __init__(self, a):
#         self.a = a
#     def __lt__(self, other):
#         return "ob1 is less than ob2" if self.a < other.a else "ob2 is les"
#     def __eq__(self, other):
#      return "Both are equal" if self.a == other.a else "Not equal"
    
#     # #ob1 = A(2)
#     #ob2 = A(3)
# ob1 = A(int(input("Enter first object 1 value: ")))
# ob2 = A(int(input("Enter first object 2 value: ")))
# print(ob1 < ob2)
# print("Enter values for comparison")
# ob3 = A(int(input("Enter first object 3 value: ")))
# ob4 = A(int(input("Enter first object 4 value: ")))
# print(ob3 == ob4)

# class B:
#     def __init__(self,num1):
#         self.num1=num1
        
#     def __add__(self, other):
#         return self.num1+other.num1
# b1=B(int(input("enter 1st no")))
# b2=B(int(input("enter 2nd no")))
# print(b1+b2)
import threading     
import time 
import datetime
import grade
class Student:
    def __init__(self,roll,name,marks):
        self.roll=roll
        self.name=name
        self.__marks=marks
        self.ad_date=datetime.date.today()-datetime.timedelta(days=30)
    def display(self):
        print(f'''
        Roll :{self.roll}
        Name : {self.name}
        AdmissionDate : {self.ad_date}
        Marks : {self.get_marks()}
        Grade : {self.cal_grade()}
            ''')
    def get_marks(self):
        return self.__marks
    def set_marks(self,marks):
        try:
            if marks<0 or marks>100:
                return ValueError("enter valid marks")
            self.__marks=marks
        
        except ValueError as v:
            print(v)
        return
    def cal_grade(self):
        return grade.cal_grade(self.__marks)
class Department:   #container
    def __init__(self,d_name):
        self.d_name=d_name
        self.students=[]
    def add(self,student):
        self.students.append(student)
    def display(self):
        print("Department",self.d_name)
        for student in self.students:
            student.display()
class Meritst(Student):
    def cal_grade(self):
        bonusmarks=min(self.get_marks()+5,100)
        return grade.cal_grade(bonusmarks)


s1=Student(101,"sanika",90)
s2=Student(102,"sejal",75)
s3=Student(103,"sneha",45)
d1=Department("Computer Science")
d2=Department("Maths")
d1.add(s1)
d1.add(s2)
d2.add(s3)

roll=int(input("Enter roll no" ))
name=input("Enter name" )
marks=int(input("Enter marks"))
s1=Student(roll,name,marks)
s1.set_marks(marks)
s1.display()
m1=Meritst(103,"sneha",87)
m1.cal_grade()
print("merit student")
m1.display()
def gen_report():
    print("report gen started...")
    time.sleep(2)
    d1.display()
    d2.display()
    print("report gen success...")
t1=threading.Thread(target=gen_report)
t1.start()
t1.join()
print("task completed")