# Hangman game

secret_word = input("Player 1, enter a secret word: ").lower()

print("\n" * 50)

word = ["_" for _ in secret_word]

mistakes = 0
max_mistakes = 9
used_letters = []

while mistakes < max_mistakes and "_" in word:
    print("\nWord:", " ".join(word))
    print("Used letters:", used_letters)
    print("Mistakes:", mistakes, "/", max_mistakes)

    guess = input("Player 2, guess a letter: ").lower()

    if guess in used_letters:
        print("You already tried that letter.")
        continue

    used_letters.append(guess)

    if guess in secret_word:
        print("Correct!")

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                word[i] = guess

    else:
        mistakes += 1
        print("Wrong guess!")

if "_" not in word:
    print("\nCongratulations! You guessed the word:")
    print("".join(word))
else:
    print("\nGame over!")
    print("The word was:", secret_word)