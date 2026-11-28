# # 10.OOP

# | Topic                 | সহজ অর্থ |
# | --------------------- | ----------------------------------------------------- |
# | **Class            ** | Blueprint / নকশা |
# | **Object           ** | Class থেকে তৈরি আসল জিনিস |
# | **Constructor      ** | Object তৈরি হওয়ার সময় চালু হয় |
# | **`__init__`       ** | Constructor-এর Python method |
# | **Instance Variable** | প্রতিটি Object-এর আলাদা data |
# | **Class Variable   ** | সব Object-এর common data |
# | **Method           ** | Class-এর ভিতরের function |
# | **Inheritance      ** | Parent class থেকে feature নেওয়া |
# | **Encapsulation    ** | Data + methods একসাথে রাখা/অ্যাক্সেস নিয়ন্ত্রণ |
# | **Polymorphism     ** | একই method name, ভিন্ন behavior |
# | **Abstraction      ** | জটিল implementation লুকিয়ে প্রয়োজনীয় interface দেখানো |

# class,object,Constructor,__init__,Instance variable,class variable,method

from abc import ABC, abstractmethod


class Student:

    instittute = "BPI"

    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    def introduce(self):
        print(f"My name is {self.name} and my roll is {self.roll}")
        print(f"My institute {self.instittute}")


Student1 = Student("Md Golam Rabbi", 743693)
Student2 = Student("Md Mitul", 743700)
Student1.introduce()
Student2.introduce()

# inheritance


class Student:
    def __init__(self, name):
        self.name = name

    def intro(self):
        print(f"My name is {self.name}.")


class Study(Student):

    def studing(self):
        print(f"{self.name} is Now Studing..")


person1 = Study("Md Golam Rabbi")
person1.intro()
person1.studing()


# Encapsulation

class acoount:
    def __init__(self, money):
        self.__money = money

    def show_balance(self):
        print(f"You balane is {self.__money}")


acoount1 = acoount(5000)


# polymorphisom

class Cat:
    def sound(self):
        print("meow")


class Dog:
    def sound(self):
        print("geow")


cat = Cat()
dog = Dog()
cat.sound()
dog.sound()


# Abstruction


class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("Wolf")


dog = Dog()
dog.sound()


# example


class Person(ABC):

    institute = "BPI"

    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("Name:", self.name)

    @abstractmethod
    def role(self):
        pass


class Student(Person):

    def __init__(self, name, roll):
        super().__init__(name)
        self.roll = roll
        self.__marks = 0

    def role(self):
        print("I am a Student.")

    def set_marks(self, marks):
        self.__marks = marks

    def show_marks(self):
        print("Marks:", self.__marks)


student = Student("Rabbi", 101)

student.introduce()
student.role()

student.set_marks(85)
student.show_marks()

print(student.institute)
