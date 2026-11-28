
House_price = 1000000
has_good_credit = True

if has_good_credit:
    down_payment = House_price * 0.1
else:
    down_payment = House_price * 0.2

print(f"Down payment: ${down_payment}")


Name = input("Enter your name: ")

name_length = len(Name)

if name_length < 3:
    print("Name Must be atleast 3 charecters .")
elif name_length > 50:
    print("Name Can be maximum 50 charecters .")
else:
    print("Name Looks Good.")


weight = input("Enter Your Weight :")
unit = input("Enter Your unit (K for kg or L for lb) :")

if unit.upper() == "L":
    converted = float(weight) * 2.20462
    print(f"Your weight in pounds is : {converted} lb")
elif unit.upper() == "K":
    converted = float(weight) * 0.453592
    print(f"Your weight in kilograms is : {converted} kg")
