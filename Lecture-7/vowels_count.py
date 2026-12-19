phrase = input("Phrase: ")
VOWELS = "aeiouAEIOU"
CONSONANTS = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
SPACE = " "
vowels_count = 0 
spaces_count = 0 
consonants_count = 0 
for char in phrase: 
    if char in VOWELS: 
        vowels_count += 1 
    elif char in CONSONANTS: 
        consonants_count += 1 
    elif char in SPACE: 
        spaces_count += 1 
print(f"Vowels count: {vowels_count}")
print(f"Spaces count: {spaces_count}")
print(f"Consonants count: {consonants_count}")