"""
Phrase: hello how are you 
Old Character: h 
New Character: b 
o/p: 
bello bow are you 
"""
phrase = input("Phrase: ")
old_char = input("Old Character: ")
new_char = input("New Character: ")
new_phrase = ""
for char in phrase: 
    new_phrase += char if char.lower() != old_char.lower() else new_char
print(f"Update Phrase: {new_phrase}")