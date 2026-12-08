word = input("Enter a word: ")
vowel_counter = 0 
"""
word = "alex"
char = a 
char = l 
char = e 
char = x 

"""
for char in word: 
    if char in "aeiouAEIOU": 
        vowel_counter += 1 

print(f"Vowel count: {vowel_counter}")