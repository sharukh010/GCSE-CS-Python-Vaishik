# lets try taking input from a user and add it to total until the user enter 0 
# when ever 0 is enterd that means we should stop 
number = None 
total = 0 
# number == 0 -> this is loop ending condition 
# number != 0 -> this is for loop continuation condition 
while number != 0: 
    number = int(input("Enter a number: "))
    total += number

print(f"Total: {total}") 