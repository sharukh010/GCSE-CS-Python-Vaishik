nums = [8,47,17,33,29]

# print(max(1,2))
# print(max(nums)) # max gives you maximum number from the list 

# print(min(nums))# minimum number from the list 

# print(sum(nums))

# it takes single item and adds to the end of the list 
# nums.append(48)
# print(nums)

# to clear all the elements inside a list 
# nums.clear() # [] empty list whose length is 0 
# print(nums)

# duplicate = nums.copy() # you can create a shallow copy of a list 
# print(duplicate)

duplicates = [1,1,2,2,2,3,3,3,3]
# number of time a values is occuring in a list 
# print(duplicates.count(1))
# print(duplicates.count(3))
# print(duplicates.count(10))


# index returns index of first occurence of the value 
# print(duplicates.index(2))
# print(duplicates.index(3))

# if the element is not present in the list the index function gives you error 
# print(duplicates.index(10))

# del duplicates # deletes the variable and data 
# del duplicates[1]

# duplicates.remove(3) # it will take a value and deletes the first occurence 

# duplicates.pop() # by default pop will delete last element 
# print(duplicates.pop(3))
"""
What is the difference between pop and remove? 
1. pop will take a index removes the element and returns the removed value 
2. remove will take a value removes the element and returns nothing
"""
# print(duplicates.remove(2))
print(duplicates)
