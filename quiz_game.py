print("====================================")
print("   Welcome to the Python Quiz Game! ")
print("====================================")

player_name = input("Enter your name: ").strip()
while player_name == "":
    print("Name cannot be empty. Please try again.")
    player_name = input("Enter your name: ").strip()

print(f"\nHello, {player_name}! Let's start the quiz.\n")

score = 0
total_questions = 3

# Question 1
print("Question 1: What is the capital city of Sri Lanka?")
answer_1 = input("Your answer: ").strip().lower()
while answer_1 == "":
    print("Please type an answer.")
    answer_1 = input("Your answer: ").strip().lower()

if answer_1 in ("sri jayawardenepura kotte", "kotte", "colombo"):
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Sri Jayawardenepura Kotte.\n")

# Question 2
print("Question 2: Which keyword is used to print output in Python?")
answer_2 = input("Your answer: ").strip().lower()
while answer_2 == "":
    print("Please type an answer.")
    answer_2 = input("Your answer: ").strip().lower()

if answer_2 == "print" or answer_2 == "print()":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is print.\n")

# Question 3
print("Question 3: What does 'CPU' stand for?")
answer_3 = input("Your answer: ").strip().lower()
while answer_3 == "":
    print("Please type an answer.")
    answer_3 = input("Your answer: ").strip().lower()

if answer_3 == "central processing unit":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Central Processing Unit.\n")

print("====================================")
print(f"Quiz Completed, {player_name}!")
print(f"Your Final Score: {score} / {total_questions}")

if score == total_questions:
    print("Excellent! You got a perfect score!")
elif score >= 2:
    print("Great job! You did really well.")
elif score == 1:
    print("Good try! A little more practice and you'll ace it.")
else:
    print("Better luck next time! Keep learning and try again.")
print("====================================")