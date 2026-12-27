n = int(input("Enter the value of N: ")) # stoping 
start = 1 
# start > n -> stop the loop 
# start <= n -> continue the loop 
# initialization -> it where the loop starts 
# start = 1 
# maintainence -> its a condition which maints the loop 
# start <= n 
# updation -> its the logic that moves to the next iteration 
# start += 1 
# in while loop initialization happens outside the loop 
# updation happens inside the loop 
while start <= n: 
    print(start)
    # moving to next element 
    start += 1
# anything that you can do using while loop can be done using for loop and anything that can be done using for loop can be done using while loop 
for number in range(1,n+1): 
    print(number)