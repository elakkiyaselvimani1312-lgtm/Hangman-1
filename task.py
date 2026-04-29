word = "apple"
guess = ""
tries = 6

while tries > 0:
    failed = 0

    for char in word:
        if char in guess:
            print(char, end=" ")
        else:
            print("_", end=" ")
            failed += 1

    print()

    if failed == 0:
        print("You Win")
        break

    letter = input("Enter letter: ")
    guess += letter

    if letter not in word:
        tries -= 1
        print("Wrong Guess")