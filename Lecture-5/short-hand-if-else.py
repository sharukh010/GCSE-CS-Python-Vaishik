import random 

# 1. Heads 
# 2. Tails 

side = random.randint(1,2)

# result = None # not yet decided (nothing)

# if side == 1: 
#     result = "Heads"
# else: 
#     result = "Tails"

result = "Heads" if side == 1 else "Tails"

print(result)