# x=300
# def fun():
#     x=200
#     print(x)
# print("global",x)
# fun()

# def meet(name):
#     def greet():
#         return "hello, "+ name +" !"
#     return greet
# g=meet("Students")
# print(g())

# total=sum(x*x for x in range(10))
# print(total)

# def count_up(n):
#     count=1
#     while count<=n:
#         yield count
#         count=count+1
# for num in count_up(10):
#     print(num)

# def fibonacci():
#     a,b=0,1
#     while True:
#         yield a
#         a,b=b,a+b
# gen=fibonacci()
# for i in range(10):
#     print(next(gen))

# text="  Welcome to IMCC "
# print(text.upper())
# print(text.strip())
# print(text.split())
# print(text.lower())
# print(text.capitalize())
# print(text.title())
# print(text.count('C'))
# print(text.find('IMCC'))
# print(text.replace('to','in'))
# print(text.startswith("We"))
# print(text.endswith("CC "))
# word=['abc','def']
# print(" ".join(word))

# text="wel123"
# print(text.isalnum())
# print(text.isalpha())
# print(text.isnumeric())
# print(text.isdigit())
# print(text.swapcase())
# statement="Welcome to IMCC"
# print(statement.partition("come"))
# print(statement.rpartition(" "))
# print(" ".isspace())
# print('100'.zfill(5))
# print(statement.encode())

# statement="Welcome to IMCC"
# l=statement.partition(" ")
# print(l)
# print(l[0])
# print(l[1])
# print(l[2])
# print(len(l))

# text="partitionoftwo"
# print(sorted(text))
# print(type(text))
# print(len(text))
# l=[3,7,8,2,5,3,9]
# print(sorted(l))

# print('1','2','3','4',sep="*")
# for i in range(5):
#      print("*"*i)

# students = ["Aditi", "Rahul", "Sneha"]
# students.append("Karan")
# print("Updated List:", students)
# print("First Student:", students[1]) 
# print("Slice of Students (first two):", students[:2])
# print("\nIterating through tuple:")
# for item in students:
#     print(item)

# numbers = range(1, 5)   
# # generates 1 to 5
# print("\nRange Sequence:", list(numbers))

# n = int(input("Enter a number: "))
# total=0
# for i in range(1, n+1):
#     total+= i
#     print("Sum =", total)

# students = {
# 101: {"Name": "Aditi", "Scores": [78, 85]},
# 102: {"Name": "Rahul", "Scores": [45, 30]}
# }
# for sid, details in students.items():
#     avg = sum(details["Scores"]) / len(details["Scores"])
#     passed = avg >= 50
#     print(details["Name"], "→ Average:", avg, "→", "Passed" if passed else "failed")
# msg = f"Student Name: {details['Name']}  scored {avg} marks" # using 
# print(msg)

# my_dict = {
# "name": "Jay",
# "age": 25,
# "city": "Pune"}
# # print("Name ", my_dict["name"]  )      
# # print(my_dict.get("age"))
# for key in my_dict:
#     print(key, my_dict[key])

# def get_max(*num):
#     if len(num) == 0:
#         return None
#     max_num = num[0]
#     for n in num:
#         if n > max_num:
#             max_num = n
#     return max_num
# print(get_max(3, 12, 32, 9, 21))
# print(get_max('arush','Payal','zarina','Yogesh'))

# def my_function(title, *args, **kwargs):
#     print(title)
#     print("CR is ",args[0], "\nLR is ",args[1])
#     print("Positional arguments:", args)
#     print("Keyword arguments:", kwargs)
# #my_function("Div B Info", "Vaibhav", "Sonal", age = 25, city = "Pune")
# my_function("Div A Info","Chintamani","Bhavya", age = 24, city = "Pune")

# x = "global"
# def outer():
#     x = "enclosing"
#     def inner():
#         x = "local"
#         print("Inner:", x)
#     inner()
#     print("Outer:", x)
# outer()
# print("Global:", x)

# x= "global"
# def change_global():
#     global x
#     x = "modified by global"
# change_global()
# print(x)  

# def operation_factory(op):
#     def add(a, b): return a + b
#     def mul(a, b): return a * b
#     if op == "add":
#         return add
#     else:
#         return mul
# f = operation_factory("add")
# print(f(3, 4))  

# # Decorator simple example
# def my_decorator(func):
#     def wrapper():
#         print("Before function call")
#         func()
#         print("After function call")
#     return wrapper
# @my_decorator
# def say_hello():
#     print("Hello!")
# say_hello()

# def make_pretty(func):
#     def inner():
#         print("I got decorated")
#         func()
#     return inner
# @make_pretty
# def ordinary():
#     print("I am ordinary")
# ordinary()


# #Demo of decorator part 2
# def make_pretty(func):
# # define the inner function 
#     def inner():
# # add some additional behavior to decorated function
#         print("I got decorated")
# # call original function
#         func()
# # return the inner function
#     return inner
# # define ordinary function
# def ordinary():
#     print("I am ordinary")
# # decorate the ordinary function
# decorated_func = make_pretty(ordinary)
# # call the decorated function
# decorated_func()

# gen_exp = (x * x for x in range(5))
# print(list(gen_exp))

# gen_exp = sum(x * x for x in range(5))
# print(gen_exp)

# n=123
# digit=[int(n) for n in str(n)]
# print(sum(digit))

# num=12345
# total =0
# while num>0:
#     digit=num%10
#     total+=digit
#     num=num//10
# print(total)

# n=int(input("enter number"))
# sum=(n*(n+1)//2)**2
# print(sum)
def pattern(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(i,end=" ")
        print()
pattern(5)

print("-"*30)

def pat(n):
    for i in range(1,n+1):
        print("*"*i)
pat(4)

print("-"*30)

def pattern(n1,n2):
    for i in range(1,n1+1):
        for s in range(n2):
            print(end=" ")
        for j in range(1,i+1):
            print(j,end=" ")
        if(i!=1):
            print("1")
        print()
        n2-= 1
pattern(5,5)

print("-"*30)

def pattern(n):
    for i in range(1,n+1):
        for j in range(i):
            print(chr(65+j),end=" ")
        print()
pattern(5)

print("-"*30)

def pattern(n):
    for i in range(1,n+1):
        for j in range(i):
            print(chr(64+i),end=" ")
        print()
pattern(5)

print("-"*30)

def pattern(n):
    for i in range(n,0,-1):
        for j in range(i):
            print(chr(65+j),end=" ")
        print()
pattern(5)

print("-"*30)

def pattern(n):
    for i in range(n,0,-1):
        for j in range(i):
            print(chr(64+i),end=" ")
        print()
pattern(5)

print("-"*30)

def pattern(n):
    for i in range(n,0,-1):
        for j in range(1,i+1):
            print(j,end=" ")
        print()
pattern(5)

print("-"*30)

t={1,0,9,5}
print(t)