import random

# Hangman stages (from 6 lives to 0)
hangman_stages = [
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / 
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |    
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |    
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |    
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    
       |    
       |
    --------
    """,
    """
       ------
       |    |
       |    
       |    
       |    
       |
    --------
    """
]

def hangman():
    # Predefined list of words
    words = ["python", "game", "hangman", "program", "code"]
    word = random.choice(words)  # Randomly select a word
    guessed_word = ["_"] * len(word)  # Start with underscores
    attempts = 6  # Number of allowed incorrect guesses
    guessed_letters = []

    print("Welcome to Hangman!")
    print("You have 6 incorrect guesses.")
    print(" ".join(guessed_word))

    while attempts > 0 and "_" in guessed_word:
        guess = input("\nGuess a letter: ").lower()

        # Validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            # Reveal correct letters
            for i in range(len(word)):
                if word[i] == guess:
                    guessed_word[i] = guess
            print("✅ Good guess!")
        else:
            attempts -= 1
            print(f"❌ Wrong guess! You have {attempts} attempts left.")
            print(hangman_stages[6 - attempts])  # Show hangman stage

        print(" ".join(guessed_word))

    if "_" not in guessed_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
    else:
        print("\n💀 Game Over! The word was:", word)

# Run the game
hangman()
