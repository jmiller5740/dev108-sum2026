# starting Guess the Number program from our textbook
# Jack Miller
# 07/29/2026
# Dev 108
# Guess the number
import random



def display_title():
    print("Guess the number!")
    print()
#get the players name
def get_name():
    
    name = input("What is your name? ")
    print(f"\nWelcome to Guess the number {name}\n I hope you are ready to play.\n")
    return name
#same thing with difficulty, checks for valid input
#returns range of numbers and no. of tries based on difficulty
def get_diff():
    while True:
        choice = input("Choose a difficulty: easy, medium, or hard. (e/m/h): ").lower()
        if choice == "e":
            return 10, 5
        elif choice == "m":
            return 100, 8
        elif choice == "h":
            return 1000, 10
        else:
            print("Please type e, m, or h for easy, medium, or hard respectively.\n")
    
def play_game(limit,try_count):    
    number = random.randint(1, limit)
    print(f"I'm thinking of a number from 1 to {limit}\n")
    print(f"You have {try_count} guesses.\n")
    count = 1

    while (count < try_count):
        print("Guess ", count, ": \n")
        guess = int(input("Your guess: "))
        if guess < number:
            print("Too low.")
            count += 1
        elif guess > number:
            print("Too high.")
            count += 1
        else:
            print(f"You guessed it in {count} tries.\n")
            return True
        
        
    print(f"\nYou have run out of guesses. The correct guess was: {number}.")
    return False

#score tracking scoreboard display function
def scoreboard(name, Ws, Ls):

    print("---------------------------------------------------\n")
    print(f"""\n{name}'s Score:\n
Wins: {Ws}   Losses: {Ls}
      \n""")

    print("---------------------------------------------------")

def main():
    display_title()
    name = get_name()
    Ws = 0
    Ls = 0
    again = "y"
    while again.lower() == "y":
        limit, try_count = get_diff()
        correct_guess = play_game(limit, try_count)
        if correct_guess == True:
            Ws += 1
        else:
            Ls += 1
        scoreboard(name, Ws, Ls)

        again = input("Would you like to play again? (y/n): ")
        print()
    print(f"Thanks for playing {name}\n Final score:\n Wins: {Ws}, Losses: {Ls}")
    
    print("Bye!")

# if started as the main module, call the main function
if __name__ == "__main__":
    main()

