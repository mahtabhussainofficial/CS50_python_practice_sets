# modules
import random
import statistics
import sys

# choose function
coin = random.choice(["head", "tail"])
print(coin)


# random function
number = random.randint(1, 10)
print(number)

# shuffle function
cards = ["jack", "queen", "three", "four"]
random.shuffle(cards)
for card in cards:
    print(card)

print(random.choices(cards, k=2))
print(random.sample(cards, k=2))
print(random.choices(cards, weights=[100, 0, 0, 0]))


# mean(average) function from statistics
print(statistics.mean([100, 95]))

# from sys (sys.argv , sys.exit)
if len(sys.argv) < 2:
    sys.exit("too few arguments")
elif len(sys.argv) > 2:
    sys.exit("too many arguments")
else:
    print("my name is ", sys.argv[1])
