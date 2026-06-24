import random
choices=["snake","water","gun"]
computer=random.choice(choices)
user=input("Enter snake,water or gun:").lower()
print("computer chose",computer)
if user==computer:
    print("Draw")
elif(user=="snake"and computer=="water") or \
    (user=="water" and computer=="gun") or \
    (user=="gun" and computer=="snake"):
    print("You win")
elif user in choices:
    print("Computer wins")
else:
    print("Invalid")