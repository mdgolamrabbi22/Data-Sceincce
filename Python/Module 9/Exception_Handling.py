
# 9.Exception Handling

# --try
# --except
# --else
# --finally
# --raise

# | Keyword | কাজ |
# | --------- | ----------------------------- |
# | `try ` | Error হতে পারে এমন code রাখে |
# | `except ` | Error হলে handle করে |
# | `else ` | Error না হলে চলে |
# | `finally ` | সবসময় চলে |
# | `raise ` | নিজের হাতে exception তৈরি করে |


# try except finally else raise


try:
    age = int(input("Enter Your age :"))
    if age < 18:
        raise ValueError("You must be age 18 or above.")

except ValueError as e:
    print("Error :", e)

else:
    print(f"Your age is {age} so you are eligiable.")


finally:
    print("programme finished!")
