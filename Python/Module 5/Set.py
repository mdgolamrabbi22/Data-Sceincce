# Set হলো এমন একটা collection যেখানে:

# একাধিক data রাখা যায়
# Duplicate value থাকে না
# Index থাকে না
# { } ব্যবহার করা হয়

# | Method           | কাজ                             |
# | ---------------- | ------------------------------- |
# | `add()`          | নতুন value যোগ                  |
# | `remove()`       | value remove                    |
# | `union()`        | দুই Set-এর সব unique value      |
# | `intersection()` | দুই Set-এর common value         |
# | `difference()`   | প্রথম Set-এ আছে, দ্বিতীয়টায় নেই |

Value = {"apple", "banana", "orange", "orange"}
# Value.add("Licu")
# Value.add("apple")
# Value.remove("orange")
# print(Value)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# union = a.union(b)
# print(union)

# intersection = a.intersection(b)
# print(intersection)

# difference = a.difference(b)
# print(difference)

# difference2 = b.difference(a)
# print(difference2)
