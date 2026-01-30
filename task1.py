import random

# List of words
word_list = ["python", "programming", "computer", "hangman", "developer"]

# Choose a random word
secret_word = random.choice(word_list)
guessed_letters = []
attempts = 6

print("🎯 Welcome to Hangman Game!")
print("Guess the word, one letter at a time.")

while attempts > 0:
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check win condition
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", secret_word)
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
    elif guess in secret_word:
        guessed_letters.append(guess)
        print("✅ Good guess!")
    else:
        guessed_letters.append(guess)
        attempts -= 1
        print("❌ Wrong guess! Attempts left:", attempts)

if attempts == 0:
    print("\n💀 Game Over! The word was:", secret_word)
