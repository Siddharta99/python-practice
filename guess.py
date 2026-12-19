import random

secret = random.randint(1,10)
attempts = 0
MAX_LIVES = 2
while True:
    try:
        guess = int(input("Guess a number from 1 to 10: "))  
    except ValueError:
        print("Please type a number!")
        continue
    attempts += 1
    if guess == secret:
        print(f"You win in {attempts} attempts!")
        break
    elif guess < secret:
        print("Your guess is less than secret")
    else:
        print("Your guess is more than secret")
    print(f"Lives left: {MAX_LIVES - attempts}")
    if attempts == MAX_LIVES:
        print(f"Game over, the number was {secret}")
        break
    