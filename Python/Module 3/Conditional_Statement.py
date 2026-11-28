# 3.Conditional Statement

# --if
# --elif
# --else
# --Nested if
# --Ternary Operator

# if,else ,elif

Age = int(input("Enter Your age :"))

if Age < 18:
    print("You are Child ! You are not adult .")
elif Age >= 18 and Age <= 30:
    print("Now You are adult ! You are now eligible to marriage .")
else:
    print("Your age is Too !")


# Nested If

Member_Age = int(input("Enter Your age :"))
has_id = True

if Member_Age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID card required")
else:
    print("You are under 18")


# Ternary Operator

# value_if_true if condition else value_if_false

number = 10
result = "Even" if number % 2 == 0 else "Odd"
print(result)
