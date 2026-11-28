"""
start 
stop 
number 

we need to find out if the number is between start to stop 

ex: 
sample input: 
1
10
3 
sample output: 
It belong to the given range 

sample input: 
1
3
4 
sample output: 
It doesn't belong to the given range 

"""

start = int(input("Start: "))
end = int(input("End: "))
number = int(input("Number: "))
if start < 0 or end < 0 : 
    start = start if start > 0 else start * -1 
    end = end if end > 0 else end * -1 
    number = number if number > 0 else number * -1 

if number >= start and number <= end: 
    print("It belongs to the given range")
else: 
    print("It doens't belong to the given range")