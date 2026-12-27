import random 

number = random.randint(1,100)
count = 0 
attempts = 7 
while attempts > 0: 
    guess = int(input("Enter your guess: "))
    count += 1
    attempts -= 1 
    if guess < number: 
        print("Too small..")
    elif guess > number: 
        print("Too big..")
    else: 
        print("Your guess is correct...")
        break 
else: # this will only get executed when the while loop condition is false otherwise it will not be executed
    print("You are out of attemps. Try again..")
print(f"You took {count} try's..")