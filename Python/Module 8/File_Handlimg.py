# file Create

import json
import csv
file = open("Test.txt", "x")
print(file)

# file write

file = open("Test.txt", "w")
file.write("Hello world")
file.close()

# file read

file = open("Test.txt", "r")
data = file.read()
print(data)

# file data append

file = open("Test.txt", "a")
text = file.write("\nI am Golam Rabbi.")
file.close()

# with open use file read

with open("Test.txt", "r") as files:
    print(files.read())
    print(files.readline())
    print(files.readlines())

# with open file use write

with open("Test.txt", "w") as file:
    file.write("Hello World \nI am Md Golam Rabbi.")


# example Txt

name = "Md Golam Rabbi"
roll = 743693
age = 20
department = "CST"

file = open("Student_Data.txt", "x")
print(file)
file.close()

with open("Student_Data.txt", "w") as file:
    file.write(f"Name :{name}\n")
    file.write(f"Roll :{roll}\n")
    file.write(f"Age :{age}\n")
    file.write(f"Department :{department}")

# example csv


with open("students.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["Name", "Roll", "Department"])
    writer.writerow(["Rabbi", 101, "CST"])
    writer.writerow(["Rahim", 102, "CT"])


with open("students.csv", "r") as file:

    reader = csv.reader(file)

    for row in reader:
        print(row)


# example json data write


student = {
    "name": "Md Golam Rabbi",
    "roll": 101,
    "department": "CST",
    "semester": 5
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

with open("student.json", "r") as file:
    read_data = json.load(file)

print(read_data)
print(read_data["name"])
