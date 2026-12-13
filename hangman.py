import random

# Step 1: Create a list of words
words = ["python", "computer", "program", "coding", "developer"]

# Step 2: Select a random word
word = random.choice(words)

# Step 3: Create an empty list for guessed letters
guessed_letters = []

# Step 4: Set maximum incorrect guesses
attempts = 6

print("Welcome to Hangman Game!")

# Step 5: Start the game
while attempts > 0:

    # Display guessed and hidden letters
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Step 6: Check whether the player won
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break

    # Step 7: Take input from user
    guess = input("Guess a letter: ").lower()

    # Step 8: Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet!")
        continue

    # Step 9: Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    # Step 10: Store guessed letter
    guessed_letters.append(guess)

    # Step 11: Check the guess
    if guess in word:
        print("Correct Guess!")
    else:
        attempts -= 1
        print("Wrong Guess!")
        print("Remaining attempts:", attempts)
        

# Step 12: Check losing condition
if attempts == 0:
    print("\nGame Over!")
    print("The correct word was:", word)
