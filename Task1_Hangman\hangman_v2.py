word = "explorer"
guessed = []
wrong = 0

stages = [
    "No parts yet",
    " O ",
    " O\n |",
    " O\n/|",
    " O\n/|\\",
    " O\n/|\\\n/",
    " O\n/|\\\n/ \\"
]

print("WELCOME TO HANGMAN GAME")

while wrong < 6:
    display = ""

    for i in word:
        if i in guessed:
            display += i + " "
        else:
            display += "_ "

    print("\n" + stages[wrong])
    print("Word:", display)
    print("Remaining attempts:", 6 - wrong)

    if "_" not in display:
        print("Congratulations! You Won!")
        break

    letter = input("Enter a letter: ").lower()

    if len(letter) != 1 or not letter.isalpha():
        print("Enter only one letter")
        continue

    if letter in guessed:
        print("Already guessed!")
        continue

    guessed.append(letter)

    if letter not in word:
        wrong += 1
        print("Wrong guess!")
    else:
        print("Correct guess!")

if wrong == 6:
    print(stages[6])
    print("Game Over!")
    print("The word is:", word)
