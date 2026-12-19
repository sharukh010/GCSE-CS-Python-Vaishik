course = "python mastery"
# p  y  t  h  o  n 
# 0  1  2  3  4  5 <- index (how many characters/items to skip from left side)
# -6 -5 -4 -3 -2 -1 <- position of the character from the right side 
# length of a string 
# print(len(course))

# without using indexes 
# for c in course: 
#     print(c)

# with using indexes 
# length = len(course)
# for i in range(length): # 0 to length-1 
#     print(course[i])

# with using negative indexes 
# length = len(course)
# for i in range(-1,-1 * (length+1),-1): 
#     print(course[i],end="")

# membership operator (in)
# left in right 
# if left is a part of right or not 
# ex: "ion" in "fashion" -> True 
# ex: "ion" in "tiger" -> False 
# ex: "ion" in "ion" -> True 