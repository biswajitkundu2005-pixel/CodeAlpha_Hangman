import random
words = ["python", "hangman", "keyboard", "science", "monitor"]

def hangman():
    word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6
    hint_used = False

    print("=" * 40)
    print("        Welcome to Hangman!")
    print("=" * 40)
    print("Type 'hint' to reveal one letter (costs 1 life)\n")

    while wrong_guesses < max_wrong:
        
        display_word = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in word
        )

        print("\nWord:", display_word)
        print("Lives remaining:", max_wrong - wrong_guesses)
        print("Guessed letters:", ", ".join(sorted(guessed_letters)) if guessed_letters else "None")

        if all(letter in guessed_letters for letter in word):
            print("\nCongratulations! You guessed the word:", word.upper())
            break

        guess = input("\nEnter a letter or type 'hint': ").lower().strip()

        if guess == "hint":
            if hint_used:
                print("Hint already used.")
            else:
                hidden_letters = [l for l in word if l not in guessed_letters]
                if hidden_letters:
                    revealed = random.choice(hidden_letters)
                    guessed_letters.append(revealed)
                    hint_used = True
                    wrong_guesses += 1
                    print(f"Hint used! Letter '{revealed}' revealed.")
                else:
                    print("No letters left to reveal.")
            print("Lives remaining:", max_wrong - wrong_guesses)
            continue

        if len(guess) != 1 or not guess.isalpha():
            print("Enter a single valid letter.")
            print("Lives remaining:", max_wrong - wrong_guesses)
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'.")
            print("Lives remaining:", max_wrong - wrong_guesses)
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"Wrong! '{guess}' is not in the word.")
            print("Lives remaining:", max_wrong - wrong_guesses)

    else:
        print("\nGame Over! The word was:", word.upper())

    play_again = input("\nPlay again? (yes/no): ").lower().strip()
    if play_again in ("yes", "y"):
        hangman()
    else:
        print("Thanks for playing!")

if __name__ == "__main__":
    hangman()