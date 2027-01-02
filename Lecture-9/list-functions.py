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
# print(duplicates)

# reverse -> will reverse all the elements inside a list 
# i.e, first element will become the last element and last element will become the first element 

# duplicates.reverse()
# print(duplicates)

# nums.sort() # by default it will sort in ascending order 
# nums.sort(reverse=True) # descending order 
# print(nums)

# append -> will insert at the end 
# insert -> insert at index that was provided 
# nums.insert(3,10)
# print(nums)

# append will add single element to the list 
# extend will add another list to the existing list 
# duplicates.extend([5,6,7,8,9])
# print(duplicates)

# print(1 + 2)
# print([1,2,3]+[4,5,6])
# print([1,2,3].__add__([4,5,6]))

letters = list() # list constructor it will give you empty list 
print(letters)

# all list operations are inplace operations i.e, it will modify the original list 
# all the string operations are not inplace they create a new copy and returns the copy original string will be uneffected 

name = "Alexander"
# string is immutable i.e, once a string is created it cannot be edited 
# print(name[0])
# name[0] = "B"
name.replace("ander","")
print(name)

# list is mutable i.e, once it is created you can add new elements , remove existing elements , updated elements using index 
duplicates[0] = 100
print(duplicates)