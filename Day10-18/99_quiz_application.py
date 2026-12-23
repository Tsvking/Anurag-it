questions = [
    ("What is 5 + 3?", "8"),
    ("What is the capital of France?", "Paris"),
    ("How many days are in a week?", "7"),
    ("What color are leaves usually?", "Green"),
    ("What is 10 - 4?", "6"),
    ("Which planet is known as the Red Planet?", "Mars"),
    ("What is 3 multiplied by 4?", "12"),
    ("How many sides does a triangle have?", "3"),
    ("What is the largest ocean?", "Pacific"),
    ("What programming language starts with P?", "Python"),
]

score = 0
for number, (question, answer) in enumerate(questions, start=1):
    response = input(f"{number}. {question} ")
    if response.strip().lower() == answer.lower():
        score += 1

print(f"Final score: {score}/10")
