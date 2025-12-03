import random

HANGMAN_PICS = [
    '''
  +---+
  |   |
      |
      |
      |
      |
=========''',
    '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''',
    '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', 
    '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''',
    '''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========''', 
    '''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========''',
    '''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
========='''
]

WORD_LIST = ["apple", "banana", "orange", "grape", "strawberry", "blueberry", "raspberry"]

def get_random_word(word_list):
    return random.choice(word_list).upper()


def display_game_state(wrong_guesses, guessed_letters, word_to_guess):
    print(HANGMAN_PICS[wrong_guesses])
    
    displayed_word = ""
    for letter in word_to_guess:
        if letter in guessed_letters:
            displayed_word += letter + " "
        else:
            displayed_word += "_ "
    print(displayed_word)
    print(f"Guessed letters: {' '.join(sorted(list(guessed_letters)))}")

def get_player_guess(guessed_letters):
    while True:
        guess = input("Guess a letter: ").upper()
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
        elif guess in guessed_letters:
            print("You already guessed that letter. Try again.")
        else:
            return guess

def play_hangman():
    word_to_guess = get_random_word(WORD_LIST)
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong_guesses = len(HANGMAN_PICS) - 1

    print("Welcome to Hangman!")

    while wrong_guesses < max_wrong_guesses:
        display_game_state(wrong_guesses, guessed_letters, word_to_guess)
        guess = get_player_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word_to_guess:
            print("Correct guess!")
            # Check if the word is fully guessed
            if all(letter in guessed_letters for letter in word_to_guess):
                print(f"Congratulations! You guessed the word: {word_to_guess}")
                break
        else:
            print("Incorrect guess!")
            wrong_guesses += 1
    else: # This 'else' block executes if the while loop finishes without a 'break' (i.e., ran out of guesses)
        print(HANGMAN_PICS[max_wrong_guesses])
        print(f"You ran out of guesses! The word was: {word_to_guess}")

if __name__ == "__main__":
    play_hangman()