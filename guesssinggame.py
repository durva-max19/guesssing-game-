import random

def color_guessing_game():
    colors = ["red", "blue", "green", "yellow", "purple", "orange"]
    secret_color = random.choice(colors)

    print("Welcome to the Color Guessing Game!")
    print("I'm thinking of one of these colors:")
    print(", ".join(colors))

    while True:
        guess = input("Guess the color: ").lower()

        if guess not in colors:
            print("That's not in the list! Try again.")
            continue

        if guess == secret_color:
            print("🎉 Correct! You guessed the color!")
            break
        else:
            print("❌ Wrong guess, try again!")

color_guessing_game()
