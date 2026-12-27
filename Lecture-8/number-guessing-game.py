import random 

number = random.randint(1,100)
count = 0 
while True: 
    guess = int(input("Enter your guess: "))
    count += 1
    if guess < number: 
        print("Too small..")
    elif guess > number: 
        print("Too big..")
    else: 
        print("Your guess is correct...")
        break 

print(f"You took {count} try's..")