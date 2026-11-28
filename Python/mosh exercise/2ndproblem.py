weight = input("Enter your weight in pound :")
kg = float(weight) * 0.45
print("Your weight in kg is :" + str(kg))

# list problem

prices = [10, 20, 30]

total = 0

for price in prices:
    total += price

print(f"Total : {total}")


item = [5, 2, 5, 2, 2]

for i in item:
    # i = i * "X"
    # print(i)
    output = " "
    for j in range(i):
        output += "X"
    print(output)


number = [5, 8, 3, 2, 9, 0]
largest = max(number)
print(f"Largest Number is : {largest}")


maximum = number[0]

for i in number:
    if i > maximum:
        maximum = i
print(f"Largest Number is : {maximum}")

item = [1, 2, 8, 4, 8, 8, 2]
uniq_item = []

for i in item:
    if i not in uniq_item:
        uniq_item.append(i)


print(uniq_item)

Phone = input("Enter your phone number : ")
translate = {
    "0": "Zero",
    "1": "One",
    "2": "Two",
    "3": "Three",
    "4": "Four",
    "5": "Five",
    "6": "Six",
    "7": "Seven",
    "8": "Eight",
    "9": "Nine"
}

output = ""
for ch in Phone:
    output += translate.get(ch, "!") + " "

print(output)

# EMOJI CONVERTER

message = input("Enter a message : ")
word = message.split(" ")
emoji = {
    ":)": "💕",
    ":(": "😞"
}

output = ""
for i in word:
    output += emoji.get(i, i) + " "

print(output)


def emoji_converter(message):
    word = message.split(" ")
    emoji = {
        ":)": "💕",
        ":(": "😞"
    }

    output = ""
    for i in word:
        output += emoji.get(i, i) + " "

    return output


message = input("Enter a message : ")
print(emoji_converter(message))


def fizzbuzz(message):
    if message % 3 == 0 and message % 5 == 0:
        return "FizzBuzz"
    elif message % 3 == 0:
        return "Fizz"
    elif message % 5 == 0:
        return "Buzz"
    else:
        return message


print(fizzbuzz(3))
