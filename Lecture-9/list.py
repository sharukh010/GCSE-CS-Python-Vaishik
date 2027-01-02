names = ["alex","bob","charlie","david","ester"]
# print(names)
# Good morning, {name}
# accessing list elements using loop without index
# for name in names: 
#     print(f"Good morning, {name}")

# print(names[2])
# print(names[1:4])
# print(names)
# print(*names) # list unpacking 
length = len(names)
# print(length)
# accessing elements using loop with indexes 
for i in range(length): # this will generate all the index 
    print(names[i])