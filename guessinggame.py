secret = 27
max_attempts = 5
count = 0
guess = 0
print("="*42)
print("Welcome to the Number Guessing Game!")
print("="*42)
print("You have 5 attempts to guess the secret number between 1 and 50.")
print("after each guess, I will tell you if your guess is too high, too low, or correct.")
while count < max_attempts:
    guess = int(input("Enter your guess: "))
    count += 1
    if guess == secret:
        print(f"Congratulations! You guessed the secret number {secret} in {count} attempts.")
        break
    elif guess < secret:
        print("Your guess is too low.")
    else:
        print("Your guess is too high.")
else:
    print(f"Sorry, you have used all your attempts. The secret number was {secret}.")
    if count == max_attempts:
        print("Better luck next time!")