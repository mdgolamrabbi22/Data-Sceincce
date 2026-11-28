# LIST
# │
# ├── append()          → শেষে যোগ
# ├── insert()          → নির্দিষ্ট জায়গায় যোগ
# ├── remove()          → value remove
# ├── pop()             → index/item remove
# ├── sort()             → সাজানো
# ├── reverse()          → উল্টানো
# ├── index()            → index খোঁজা
# ├── count()            → কতবার আছে
# │
# ├── Indexing           → একটা item বের করা
# ├── Slicing            → কয়েকটা item একসাথে বের করা
# ├── Nested List        → List-এর ভিতরে List
# └── List Comprehension → এক লাইনে List তৈরি

Student = ["Rabbi", "Rasel", "Mitul", "Saykot"]
# Student.append("Asif")
# Student.insert(0, "Alvi")
# Student.remove("Rasel")
# Student.pop(1)
# Student.pop()
# Index = Student.index("Mitul")
# print(Index)
# print(Student)

Roll = [10, 5, 1, 8, 7, 6, 9, 5, 8]
# Roll.sort()
# Roll.sort(reverse=True)
# Roll.reverse()
# Counting = Roll.count(8)
# print(Counting)
# Slicing = Roll[1:5]
# Slicing = Roll[::2]
# print(Slicing)
# Slicing = list[start : stop]
# print(Roll)

# Nested List

# Student_List = [
#     ["Rabbi", 1],
#     ["Mitul", 2],
#     ["Saykot", 3]
# ]
# data = Student_List[0][1]
# print(data)

# List Comprehension

# Formula = [expression for item in iterable]

# numbers = [i for i in range(1, 11) if i % 2 == 0]

# print(numbers)
