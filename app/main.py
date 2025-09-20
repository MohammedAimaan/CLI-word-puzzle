import random as rand

word_file = r"D:\AI projects\word_game\wordslist.txt"

def loads_file(word_file):
    try:
        with open(word_file, "r") as file:
            word_list = file.read().split()
            return word_list
    except FileNotFoundError:
        print(f"Error: File {word_file} not found.")
        return []
    except Exception as e:
        print(f"An error occurred: {e}")
        return []

def masking_word(word_list, difficulty):
    word = rand.choice(word_list)
    masked_word = list("_" * len(word))
    if difficulty == "easy":
        reveal_count = max(1, len(word) // 2)
    elif difficulty == "medium":
        reveal_count = max(1, len(word) // 3)
    elif difficulty == "hard":
        reveal_count = 1
    else:
        print(f"Invalid difficulty: {difficulty}. Defaulting to medium.")
        reveal_count = max(1, len(word) // 3)  # Fallback to medium if invalid
    
    revealed_position = set()
    while len(revealed_position) < reveal_count:
        pos = rand.randint(0, len(word) - 1)
        revealed_position.add(pos)
    for pos in revealed_position:
        masked_word[pos] = word[pos]
    print(masked_word)
    return masked_word, word

def no_of_tries(word):    
    tries = len(word) + 2
    print(f"You have only {tries} tries to guess the word!!")
    return tries

def word_guessing(word, tries, masked_word):
    guesses = set()
    for ch in masked_word:
        if ch != "_":
            guesses.add(ch)
    while tries > 0 and "_" in masked_word:
        guess = input("Enter your guess: ").lower()
        if guess.isalpha() and len(guess) == 1:
            if guess in guesses:
                print("You have already guessed this letter")
                tries -= 1
                print(f"You have only {tries} tries to guess the word!!")
                continue
            guesses.add(guess)
            print(guesses)
            if guess in word:
                masked_word = "".join(letter if letter.lower() in guesses else "_" for letter in word)
                print("Correct!!!")
            else:
                tries -= 1
                if tries != 0:
                    print(f"Wrong!!! {tries} tries left")
                else:
                    print("You have used all your tries.")
            print(masked_word)
        else:
            print("Enter a correct input!! Only alphabets allowed.")
            tries -= 1
            print(f"Only {tries} tries left!!")
    if "_" not in masked_word:
        print("Congratulations!!!! You have guessed the correct word.")
    else:
        print("Better luck next time!!!")
    return masked_word  # Return for consistency, though not used in main

print("--------Welcome to word guessing game!--------")
print("Please select the difficulty of the game: 1. Easy 2. Medium 3. Hard 4. Quit")

while True:
    difficulty = input("Enter the number of difficulty: ")
    if difficulty == "1":
        difficulty = "easy"
        break
    elif difficulty == "2":
        difficulty = "medium"
        break
    elif difficulty == "3":
        difficulty = "hard"
        break
    elif difficulty == "4":
        print("Thank you for playing!!!")
        exit()
    else:
        print("Invalid Number. Please enter 1, 2, 3, or 4.")

# Only proceed with game logic after valid difficulty is selected
word_list = loads_file(word_file)
if not word_list:  # Check if word_list is empty (e.g., file not found)
    print("Cannot start game due to empty word list.")
else:
    masked_word, word = masking_word(word_list, difficulty)
    total_tries = no_of_tries(word)
    word_guessing(word, total_tries, masked_word)