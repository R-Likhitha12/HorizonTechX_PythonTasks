import random

# List of predefined words
words = ["python", "apple", "laptop", "camera", "school"]

# Choose a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum wrong attempts
attempts = 6

print("=" * 40)
print("        WELCOME TO HANGMAN")
print("=" * 40)

while attempts > 0:

    # Display the word
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Guessed Letters:", " ".join(guessed_letters))
    print("Attempts Left:", attempts)

    # Check if the word is guessed
    if "_" not in display:
        print("\n🎉 Congratulations! You guessed the word correctly.")
        break

    # Take input
    guess = input("\nEnter a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter only one alphabet.")
        continue

    # Check duplicate guess
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print("✅ Correct Guess!")
    else:
        attempts -= 1
        print("❌ Wrong Guess!")

# If player loses
if attempts == 0:
    print("\n😢 Game Over!")
    print("The correct word was:", word)

print("\nThank you for playing Hangman!")