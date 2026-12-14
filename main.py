import random

# Get word list
with open("words/goodwords.txt", "r") as file:
    goodwords = [line.strip().lower() for line in file]

with open("words/words.txt", "r") as file:
    word_list = [line.strip().lower() for line in file]

word = random.choice(goodwords).strip()
word_set = set(word_list)

# Display strings
GREEN_COLOR = "\033[42m"
YELLOW_COLOR = "\033[43m"
GRAY_COLOR = "\033[100m"
RESET = "\033[0m"

def main():
    attempt_num = 0
    while attempt_num < 6:
        print(f"ATTEMPT NUMBER {attempt_num + 1}")
        attempt = input("Guess the 6-letter word!\n").lower()

        if attempt == word:
            displays = check_wrong(attempt, word)
            display_feedback(attempt, displays)
            print("You correctly guessed the word!")
            break
        elif len(attempt) != 6 or not valid_guess(attempt):
            print("Not a valid attempt!")
        else:
            displays = check_wrong(attempt, word)
            display_feedback(attempt, displays)

            attempt_num += 1

    if attempt_num == 6:
        print(f"All guesses are wrong! The word is: {word.upper()}")
    
def valid_guess(attempt):
    return attempt in word_set

def check_wrong(attempt, word):
    display = ["GRAY"] * len(word)

    # Count available letters in the target
    word_frequency = {}

    for letter in word:
        word_frequency[letter] = word_frequency.get(letter, 0) + 1

    # PASS 1: Identify green letters
    for i in range(len(attempt)):
        if attempt[i] == word[i]:
            display[i] = "GREEN"
            word_frequency[attempt[i]] -= 1

    # PASS 2: Identify yellow letters
    for i in range(len(attempt)):
        if display[i] != "GREEN" and word_frequency.get(attempt[i], 0) > 0:
                display[i] = "YELLOW"
                word_frequency[attempt[i]] -= 1

    return display

def display_feedback(attempt, displays):
    display_colors = {
        'GREEN': GREEN_COLOR,
        'YELLOW': YELLOW_COLOR,
        'GRAY': GRAY_COLOR
    }

    display = ''

    for letter, color in zip(attempt, displays):
        display += display_colors[color] + letter.upper() + RESET + " "

    print(display)

if __name__ == "__main__":
    main()
