
name = input("Enter your name: ")

print(f"Welcome to the Pub Quiz, {name}! Have fun!")

questions = [
    # Question 1
    {"question1": "Which of the following is NOT a primary colour?"},
    {"A": "Red", "B": "White", "C": "Blue"}
]

print(questions[0]["question1"])

for key, value in questions[1].items():
    print(f"{key}: {value}")

answer1 = input("Your answer: ")

if answer1.strip().upper() == "B":
    print("Correct!")

else:
    print(f"Incorrect! The correct answer was B: {questions[1]['B']}")
