# DICTIONARY
# │
# ├── keys()           → সব Key
# ├── values()         → সব Value
# ├── items()          → Key + Value
# ├── get()            → Value খোঁজা
# ├── update()         → যোগ/পরিবর্তন
# └── pop()            → remove

Student = {
    "name": "Rabbi",
    "Age": 20,
    "Dept": "CST"
}

# keys = Student.keys()
# print(keys)

# Value = Student.values()
# print(Value)

# item = Student.items()
# print(item)

# print(Student.get("name"))
# print(Student.get("age"))
# print(Student.get("age", 20)) Defalt value set

# update_Data = Student.update({"Age": 21})
# add_value = Student.update({"Dist": "Jhalakhati"})
# print(Student)

# remove_data = Student.pop("Age")
# print(remove_data)
# print(Student)
