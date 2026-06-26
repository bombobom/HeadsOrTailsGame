import random
headCounter = 0
tailCounter = 0

name = input("Who are you?\n")
print("Hello, " + str(name) + "!")

print("Tossing a coin...")
for i in range(3):
    if random.randint(0, 1) == 0:
        print("ROUND" + str(i + 1) + ": Heads")
        headCounter += 1
    else:
        print("ROUND" + str(i + 1) + ": Tails")
        tailCounter += 1

print("Heads: " + str(headCounter) + ", Tails: " + str(tailCounter))

if headCounter > tailCounter:
    print(str(name) + " won!")
else:
    print(str(name) + " lost!")
