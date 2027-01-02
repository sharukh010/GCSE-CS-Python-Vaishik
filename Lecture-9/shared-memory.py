# name = "alex"
# student = "alex" 
# father = "alex"
# brother = "alex"
# # in python if multiple variables are storing same value then python will not assign individual memory for each copy instead it will only store single copy and assign its reference to multiple variables 
# # it is read only shared memory 
# brother = "bob"
# print(name,student)
# print(id(name),id(student))
# print(id(father),id(brother))

age = 17 
date = 17 

date = date + 1 
print(id(age),id(date))