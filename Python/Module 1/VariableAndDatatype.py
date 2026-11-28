# 1. variable and data types
# --int
# --float
# --str
# --bool
# --none
# -----------
# --type()
# --type casting
# --input()

# variable declaration
int_number = 10  # int
float_number = 20.5  # float
String = "Hello"  # str

# data Type

# intger = Pure number without decimal point

first_int = 10
secound_int = 20
result_int = first_int + secound_int
print(result_int)
print(type(result_int))  # <class 'int'>

# float = Number with decimal point

first_float = 10.5
secound_float = 20.5
result_float = first_float + secound_float
print(result_float)
print(type(result_float))  # <class 'float'>

# String = Collection of characters

first_string = "Hello"
secound_string = "World"
result_string = first_string + " " + secound_string
print(result_string)
print(type(result_string))  # <class 'str'>

# boolean = True or False

first_boolean = True
secound_boolean = False
print(first_boolean)
print(type(first_boolean))

# none = None

first_none = None
print(first_none)
print(type(first_none))  # <class 'NoneType'>

# Type Casting

# int to float

number1 = 10
number2 = 20
result = number1 + number2
print(result)
print(type(result))  # <class 'int'>
print(float(result))
print(type(float(result)))  # <class 'float'> (type casting int to float)

# int to bool

first_number = 10
second_number = 20
result_number = first_number + second_number
print(result_number)
print(type(result_number))  # <class 'int'>
print(bool(result_number))  # True (type casting int to bool)
print(type(bool(result_number)))  # <class 'bool'> (type casting int to bool)

# float to int

float_number1 = 10.5
int_convert = int(float_number1)
print(int_convert)  # 10 (type casting float to int)
print(type(int_convert))  # <class 'int'> (type casting float to int)

# float to bool

float_number2 = 20.5
bool_convert = bool(float_number2)
print(bool_convert)  # True (type casting float to bool)
print(type(bool_convert))  # <class 'bool'> (type casting float to bool)

# str to int

str_number = "10"
int_convert = int(str_number)
print(int_convert)  # 10 (type casting str to int)
print(type(int_convert))  # <class 'int'> (type casting str to int)


# input

name = input("Enter your name: ")
age = input("Enter your age: ")
print(f"Hello {name}, you are {age} years old.")
