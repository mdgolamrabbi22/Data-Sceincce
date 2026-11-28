import csv
import json

with open("student.json", "r") as file:
    read_data = json.load(file)

print(read_data)


with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for data in reader:
        print(data)
