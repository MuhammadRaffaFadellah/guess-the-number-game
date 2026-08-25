import random

def choose_difficulty():
    print("\n=== CHOOSE DIFFICULTY LEVEL ===")
    print("1. Easy ( 1 - 50, 10 Attempts)")
    print("2. Medium ( 1 - 100, 7 Attempts)")
    print("3. Hard ( 1 - 200, 5 Attempts)")

    while True:
        choice = input("Choose difficulty (1/2/3): ")

        if choice == '1':
            return 50, 10
        elif choice == "2":
            return 100, 7
        elif choice == "3":
            return 200, 5
        else :
            print("Invalid choice. Please select 1, 2, or 3.")

def play_game():
    max_number, max_attempts = choose_difficulty()

    secret_number = random.randint(1, max_number)
    attempts = 0

    print(f"\nI'm thinking of a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts to guess the number!")

    while attempts < max_attempts:
        user_input = input("\nEnter your guess: ")

        # Pastikan pemain memasukkan angka
        if not user_input.isdigit():
            print("Invalid input. Please enter a number!")
            continue

        guess = int(user_input)
        attempts += 1

        # Periksa apakah angka tebakan pemain lebih rendah, lebih tinggi, atau benar coy
        if guess < 1 or guess > max_number:
            print(f"Please enter a number between 1 and {max_number}.")
            attempts -= 1
            continue

        # Periksa angka tebakan pemain apakah benar
        if guess == secret_number:
            score = (max_attempts - attempts + 1) * 100

            print("\nCONGRATULATIONS! You've guessed the number!")
            print(f"The number was {secret_number} !")
            print(f"You guessed it in {attempts} attempts!")
            print(f"Your score is: {score} points!")

            return score

        # Jika angka lebih rendah / lebih tinggi
        if guess < secret_number:
            print("Too Low!")
        else:
            print("Too High!")

        # Hint
        difference = abs(secret_number - guess)

        if difference <= 5:
            print("Very Close!!!")
        elif difference <= 10:
            print("Close one...")
        elif difference <= 15:
            print("Hmm... Not even close.")
        elif difference <= 20:
            print("You're way off!")
        elif difference <= 25:
            print("Meh, you're not even close!")
        else:
            print("Just give up, you're not even close!")

        remaining_attempts = max_attempts - attempts
        print(f"Attempts left: {remaining_attempts}")

    print("\nGAME OVER!")
    print(f"The correct number was: {secret_number}.")

    return 0

def main():
    high_score = 0

    print("================================")
    print("WELCOME TO THE NUMBER GUESS GAME! 😈")
    print("================================")

    while True:
        score = play_game()

        if score > high_score:
            high_score = score
            print(f"New high score: {high_score}!")

        elif high_score > 0:
            print(f"Current high score: {high_score}")

        while True:
            play_again = input("\nPlay Again? (y/n)").lower()

            if play_again == "y":
                break
            elif play_again == "n":
                print("\nThanks for playing!")
                return
            else:
                print("Please enter 'y' or 'n'")

main()