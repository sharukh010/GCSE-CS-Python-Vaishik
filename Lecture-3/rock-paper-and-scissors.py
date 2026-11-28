import random 

ROCK = 1 
PAPER = 2 
SCISSORS = 3 

program_choice = random.randint(1,3)
print("""Options: 
1. Rock 
2. Paper 
3. Scissors""")
user_choice = int(input("Enter your choice: "))
if user_choice < 1 or user_choice > 3: 
    user_choice = ROCK
    print("Invalid choice. Going with Rock")

print("="*15)
if program_choice == ROCK: 
    print("Program: ROCK")
elif program_choice == PAPER: 
    print("Program: PAPER")
elif program_choice == SCISSORS: 
    print("Program: SCISSORS")

if user_choice == ROCK: 
    print("User: ROCK")
elif user_choice == PAPER: 
    print("User: PAPER")
elif user_choice == SCISSORS: 
    print("User: SCISSORS")


if program_choice == ROCK: 
    if user_choice == PAPER: 
        print("Winner: User")
    elif user_choice == SCISSORS: 
        print("Winner: Program")
    else: 
        print("It's a draw")
elif program_choice == PAPER: 
    if user_choice == ROCK: 
        print("Winner: Program")
    elif user_choice == SCISSORS: 
        print("Winner: User")
    else: 
        print("It's a draw")
elif program_choice == SCISSORS: 
    if user_choice == ROCK: 
        print("Winner: User")
    elif user_choice == PAPER: 
        print("Winner: Program")
    else: 
        print("It's a draw")

