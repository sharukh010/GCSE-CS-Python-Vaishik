QUESTION1 = "What is complex number i equal to?"
ANSWER1 = "Square root of negative 1"

QUESTION2 = "What is the 3rd row of pascals triangle?"
ANSWER2 = "1 3 3 1"

QUESTION3 = "What is pi equal to?"
ANSWER3 = "3.14"

QUESTION4 = "What is the area of a trapezium forumla?"
ANSWER4 = "1/2(a+b)h"

QUESTION5 = "What is the volume of a sphere formula?"
ANSWER5 = "4/3r^3"

QUESTION6 = "What is 5! equal to??"
ANSWER6 = "120"

QUESTION7 = "Solve for x: x^2 + 4x + 3"
ANSWER7 = "x = -1 or x = -3"

QUESTION8 = "How to find the gradient of a linear graph?"
ANSWER8 = "Change in y/change in x"

QUESTION9 = "What does finding the second derivitave do?"
ANSWER9 = "Identifies if a graph has a maximum or minimum point"

QUESTION10 = "What is the square root of 81?"
ANSWER10 = "9 or -9"

"""
Problems: 
1. case sensitivity -> change the prompt and question to lower while comparing 
2. space senstivity
3. unable to answer partial questions
"""
while True: 
    prompt = input("Prompt: ")
    if prompt == QUESTION1: 
        print(f"Response: {ANSWER1}")
    elif prompt == QUESTION2: 
        print(f"Response: {ANSWER2}")
    elif prompt == QUESTION3: 
        print(f"Response: {ANSWER3}")
    elif prompt == QUESTION4: 
        print(f"Response: {ANSWER4}")
    elif prompt == QUESTION5: 
        print(f"Response: {ANSWER5}")
    elif prompt == QUESTION6: 
        print(f"Response: {ANSWER6}")
    elif prompt == QUESTION7: 
        print(f"Response: {ANSWER7}")
    elif prompt == QUESTION8: 
        print(f"Response: {ANSWER8}")
    elif prompt == QUESTION9: 
        print(f"Response: {ANSWER9}")
    elif prompt == QUESTION10: 
        print(f"Response: {ANSWER10}")
    elif prompt == "quit": 
        print("Exiting...")
        break 
    else: 
        print("Response: Sorry couldn't answer this question..")