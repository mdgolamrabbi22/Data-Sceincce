# --2.Tuple

# 👉 Packing = গুছিয়ে একসাথে রাখা 📦
# 👉 Unpacking = খুলে আলাদা করা 📤

# Packing

Student = ("Rabbi", 101, "CST")
print(Student)

# Unpacking

Name, Roll, Departement = Student
print(Name)
print(Roll)
print(Departement)

number = (10, 20, 4, 1)
a, *b = number
print(a)
print(b)

# value swaping
a = 10
b = 20
a, b = b, a
print(a)
print(b)
