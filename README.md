# Python-weather-app
First semester college assignment and practice code

import random

def start_game():
    secret_number = random.randint(1, 50)
    attempts = 0
    print("--- Welcome to the Number Guessing Game ---")
    print("Maine 1 se 50 ke beech ek number socha hai. Guess karo!")

    while True:
        try:
            guess = int(input("Apna guess likhein: "))
            attempts += 1

            if guess < secret_number:
                print("Thoda bada number socho!")
            elif guess > secret_number:
                print("Thoda chhota number socho!")
            else:
                print(f"Shabaash! Aapne {attempts} attempts mein sahi number ({secret_number}) pehchan liya.")
                break
        except ValueError:
            print("Kripya sirf number hi dalein.")

if __name__ == "__main__":
    start_game()
