
# 4.Loop
# --for
# --while
# --range()
# --break
# --continue
# --pass
# --nested loop

# For Loop

# ব্যবহার করি যখন আমরা জানি বা নির্দিষ্টভাবে বলতে পারি কতগুলো item/বার নিয়ে কাজ করতে চাই।

for number in range(5):
    print(number)

# range হলো:

# একটা নির্দিষ্ট সংখ্যার sequence তৈরি করার সহজ উপায়।

# 1. range(5)
# 2. range(start ,stop )
# 3. range (start , stop , step )

for i in range(1, 10):
    print(i)

for i in range(0, 10, 2):
    print(i)

for i in range(10, -5, -1):
    print(i)

# While Loop মানে:

# যতক্ষণ condition True, ততক্ষণ কাজ করতে থাকো।

count = 1
while count < 10:
    print(count)
    count += 1

# break মানে:

# Loop একদম বন্ধ করে দাও।
# 🧠 Real-Life Example
# ধরো তুমি 10 জন student-এর মধ্যে search করছো।
# যেই student-কে পেয়ে গেলে:
# "আর search করার দরকার নেই।"

for i in range(10):
    if i == 5:
        break
    print(i)

# continue মানে:

# এইবারের কাজটা skip করো, কিন্তু loop বন্ধ করো না।

for i in range(10):
    if i == 2:
        continue
    print(i)

# pass = এর মানে:

# এখন কিছু করো না।
# ধরো তুমি ভবিষ্যতে একটা code লিখবে, কিন্তু এখনো লিখোনি।
# কিছুই করো না, কিন্তু code flow স্বাভাবিকভাবে চলবে।

age = []
for i in age:
    pass

# Nested Loop

for class_number in range(1, 6):
    for Student in range(5):
        print(f"Class Number {class_number} and Student Number {Student}")


# Exercise 1

for i in range(10):
    if i % 2 == 0:
        print(i)

# Exercise 2

for i in range(1, 6):
    for j in range(i):
        print("#", end=" ")
    print()
