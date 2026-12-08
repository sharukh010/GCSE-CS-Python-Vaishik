# strings are sequences of characters 
# strings can be created with either 'single quote' or "double quote"


name = "Alex"
gender = 'Male'


# lenght of a string using len() 
# print(len(name))
# print(name)

# indexes are positions of characters in a string they start from 0 go until length -1
# index tells you how many character you need to skip from left 
# A  l  e  x 
# 0  1  2  3 positive 
#-4 -3 -2 -1 negative (position form last character -1 to -length)

# syntax of accessing index in string: variable_name[index]

# print(name[2]) # valid index 

# print(name[4]) # not valid 

# print(name[-3])

# print(name[-5]) # invalid index 


# string slicing [start:end:step]
# start -> position to start the slicing 
# end -> when to stop slicing (it stops just before stop index)
# step -> how much to add to get next index 
# start,end,step -> optional 
# start default = 0 
# end default = length 
# step default = 1 

# print(name[0:3])
# print(name[:3])
# print(name[0:])
# print(name[1::2])

print(name[::-1]) # reverse a string 