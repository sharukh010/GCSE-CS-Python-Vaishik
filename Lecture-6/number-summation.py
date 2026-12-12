start = int(input("Start: "))
end = int(input("End: "))
total = 0 
for num in range(start,end+1): 
    total += num 

print(f"Total: {total}")