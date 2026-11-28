score = int(input("Enter your score: "))

if score >100: 
    print("Score must be between 1-100")
elif score >= 90 and score <= 100: 
    print("Grade: A+")
elif score >= 80: 
    print("Grade: A")
elif score >= 70: 
    print("Grade: B+")
elif score >= 60: 
    print("Grade: B")
elif score >= 50: 
    print("Grade: C")
elif score >= 40: 
    print("Grade: D")
elif score >= 0:
    print("Grade: F")
else:
    print("Score must be between 1-100")