import random

number = random.randint(1, 10)
print("Guess a number between 1 and 10")

for attempt in range(3):
    guess = int(input(f"Attempt {attempt + 1}: "))
    
    if guess == number:
        print("Correct! You win!")
        break
    else:
        print("Wrong!")

print(f"The number was: {number}")
