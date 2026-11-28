# | Method         | কাজ                     | Example                      |
# | -------------- | ----------------------- | ---------------------------- |
# | `upper()`      | বড় হাতের                | `"hello".upper()` → `HELLO`  |
# | `lower()`      | ছোট হাতের               | `"HELLO".lower()` → `hello`  |
# | `strip()`      | শুরু/শেষের space remove | `" hi ".strip()` → `hi`      |
# | `replace()`    | text পরিবর্তন           | `"Hi".replace("Hi","Hello")` |
# | `split()`      | String → List           | `"a b".split()`              |
# | `join()`       | List → String           | `" ".join(["a","b"])`        |
# | `find()`       | text-এর index খোঁজা     | `"hello".find("e")`          |
# | `startswith()` | শুরু চেক                | `"Hello".startswith("He")`   |
# | `endswith()`   | শেষ চেক                 | `"Hello".endswith("lo")`     |
# | `f-string`     | variable + text         | `f"Hello {name}"`            |

# upper_string

uper_name = "Md Golam Rabbi"
print(uper_name.upper())

# lower String

lower_name = "MD GOLAM RABBI"
print(lower_name.lower())

# string strip

strip_name = "  Md Golam Rabbi   "
print(strip_name.strip())

# replace string

rep_name = "I love Java."
print(rep_name.replace("Java", "Phython"))

# string split

split_list = "I love Japan"
print(split_list.split())

# string join

join_word = ['I', 'love', 'Japan']
print(" ".join(join_word))

# string data find

find_data = "I love Bangladesh."
print(find_data.find("love"))

# string first word

startswidth = "Hello World"
print(startswidth.startswith("Hello"))
print(startswidth.startswith("world"))

# string last word

endswidth = "Hello World"
print(endswidth.endswith("Hello"))
print(endswidth.endswith("World"))

# string last word real life example

filename = "photo.jpg"
print(filename.endswith(".jpg"))

# string formating f_string

name = input("enter your name :")
age = int(input("enter your age :"))

print(f"My name is {name} and age is {age}.")
