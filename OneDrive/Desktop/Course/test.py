import random
class Dice:
    def roll(self):
        return random.randint(1,6)
dice=Dice()
result=dice.roll()
print("Dice rolled :",result)

while result==6:
    print("6 came Rolling again")
    result =dice.roll()
    print("Dice rolled :",result)