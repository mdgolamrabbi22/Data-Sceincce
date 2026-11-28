import random


class Dice:

    def roll(self):
        first = random.randint(8, 15)
        secound = random.randint(16, 25)
        return first, secound


dice = Dice()
detail = dice.roll()
print(detail)
