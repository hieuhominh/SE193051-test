"""Write a Python program that asks the user to enter a student’s score (0–100) and then prints out the grade according to this rule:
A: 90 – 100
B: 80 – 89
C: 70 – 79
D: 60 – 69
F: below 60
"""

user_score = input("Enter your score (0 - 100): ")
try:
    score = float(user_score)
    if score < 0 or score > 100:
        print("Error: Score must be between 0 and 100.")
    elif score >= 90:
        print("Grade: A")
    elif score >= 80:
        print("Grade: B")
    elif score >= 70:
        print("Grade: C")
    elif score >= 60:
        print("Grade: D")
    else:
        print("Grade: F")
except ValueError:
    print("Error: Invalid input. Please enter a numeric value.")
