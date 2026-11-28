# FUNCTION
# │
# ├── def
# │   └── Function তৈরি
# │
# ├── Parameter
# │   └── Function-এর definition-এ variable
# │
# ├── Argument
# │   └── Function call করার সময় actual value
# │
# ├── return
# │   └── Function থেকে result ফেরত পাঠায়
# │
# ├── Default Parameter
# │   └── আগে থেকেই value দেওয়া
# │
# ├── Keyword Argument
# │   └── parameter-এর নাম দিয়ে value দেওয়া
# │
# ├── *args
# │   └── অনেক positional argument → Tuple
# │
# ├── **kwargs
# │   └── অনেক keyword argument → Dictionary
# │
# ├── Scope
# │   └── Variable কোথায় ব্যবহার করা যাবে
# │
# ├── Local Variable
# │   └── Function-এর ভিতরের variable
# │
# ├── Global Variable
# │   └── Function-এর বাইরের variable
# │
# └── Lambda
#     └── ছোট এক লাইনের Function

# default parameter

def student(name, age=20):
    return (f"My name is {name}.My age is {age}.")


print(student("Md Golam Rabbi"))
print(student("Md Golam Rabbi", 25))

# keyword argument


def Student_list(name, roll):
    return (f"student name {name} and roll is {roll}.")


print(Student_list(roll=2, name="GR"))

# args()


def add(*args):
    total = 0
    for i in args:
        total += i

    return total


print(add(10, 20, 30, 40))
print(add(10, 20, 30))
print(add(10, 20, 30, 40, 50))
print(add(10, 20))

# kwargs


def student_data(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}.")
    return


data = student_data(name="GR", age=20, roll=743693)
data = student_data(name="GR", roll=743693)
print(data)

# Local variable


def data():
    name = "Gr"
    return name


print(data())

# global variable

name = "Md Golam rabbi"


def nameli():
    return (name)


print(nameli())
print(name)

# lamda function

# lambda parameters : expression


def add(a, b): return a + b


print(add(10, 20))
