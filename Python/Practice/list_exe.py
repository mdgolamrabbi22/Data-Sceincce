# Problem 1 

numbers = [1, 2, 3, 4, 5, 6]
even = [x for x in numbers if x % 2 == 0]
print(even)

even = []
for x in numbers:
    if x % 2 == 0:
        even.append(x)
        
print(even)

# Problem 2

numbers = [10, 15, 20, 25, 30]
odd = [x for x in numbers if x % 2 == 1]
print(odd)

odd = []
for x in numbers:
    if x % 2 == 1:
        odd.append(x)
print(odd)

# Problem 3

names = ["rahim", "karim", "salam"]
nam=[]
for x in names:
    nam.append(x.upper())

print(nam)

# problem 4 

words = ["apple", "banana", "kiwi"]

length =[]

for x in words:
    length.append(len(x))
    
print(length)

# problem 5

fruits = ["apple", "banana", "cherry", "kiwi"]
a=[]
for x in fruits:
    if "a" in x:
        a.append(x)
print(a)

am = [x for x in fruits if "a" in x]
print(am)

# problem 6

numbers = [1, 2, 3, 4, 5]
square = []
for x in numbers:
    square.append(x**2)
print(square)

# problem 7

numbers = [2, 8, 1, 10, 3, 7]
a=[]
for x in numbers:
    if x > 5 :
        a.append(x)
        
print(a)

b = [x for x in numbers if x > 5]
print(b)

# Problem 8
words = ["hello", "", "world", "", "python"]
emty =[]
for x in words:
    if x != "":
        emty.append(x)
print(emty)

# prolem 9 

numbers = [1, 2, 3, 4]
mul = []
for x in numbers:
    mul.append(x *2)

print(mul)

# Problwm 10

names = ["Rahim", "Karim", "Salam"]

let = [] 
for x in names:
    let.append(x[0])

print(let)


# Problem 11 

numbers = [1, 2, 3, 4, 5, 6]
square = []
for x in numbers:
    if x % 2 == 0:
        square.append(x**2)

print(square)

# Problem 12
 
names = ["rahima", "karim", "salam", "rony"]
name = []

for x in names:
    if 3 < len(names):
        name.append(x.upper())
print(name)

# Problem 13

numbers = [-2, 5, -1, 7, 0, -3]
positive=[]
for x in numbers:
    if 0 <= x:
        positive.append(x)
print(positive)

# Problem 14

numbers = [1, 2, 3, 4, 5]
odd =[]
for x in numbers:
    if x % 2 != 0:
        odd.append(x * 2)
print(odd)

# Probvlem 15 

words = ["apple", "banana", "orange", "grape", "umbrella"]
vowel = ["a","e","i","o","u"]

find=[]


for x in words:
    if x[0] in vowel:
        find.append(x)
        
print(find)


# Problem 16

names = ["rahim", "karim", "salam"]
revers = []
for x in names:
    revers.append(x[::-1]) 
print(revers)

# Problem 17

numbers = [1, 2, 2, 3, 4, 4, 5]
dup = []
for x in numbers:
    if x not in dup:
        dup.append(x)
        
print(dup)

# Problem 19 

numbers = [1, 2, 3, 4]
res = []
for x in numbers:
    res.append(str(x))
    
print(res)

# Problem 20 

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
list3 = []

for x in list1:
    if x in list2:
        list3.append(x)
        
print(list3)