import time

guess = int(input("Guess current second (0-59):  "))
current = int(time.strftime("%S"))
 
print("Actual seconds", current)

if guess == current:
    print("Correct!!!!")
else:
    print("WRONG !!!!")