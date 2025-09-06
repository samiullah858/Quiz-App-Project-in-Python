import json
import random
import time


def load_question():
    with open("questions.json", "r") as f:
        questions = json.load(f)["quiz"]
    return questions


def get_random_question(question, num_question):
    if num_question > len(question):
        num_question = len(question)
    return random.sample(question, num_question)


def ask_question(question):
    print(question["question"])
    # Fixed "options" reference
    for i, option in enumerate(question["options"], 1):
        # Fixed variable name from "options" to "option"
        print(f"{i}. {option}")

    while True:
        try:
            num = int(input("Enter the correct Option: "))
            if 1 <= num <= len(question["options"]):
                break
            else:
                print("Invalid Number. Please enter a valid option.")
        except ValueError:  # Specified exception type for better error handling
            print("Invalid input. Please enter a number.")

    return question["options"][num - 1] == question["answer"]


question = load_question()
total_question = int(input("Enter the number of questions: "))
random_question = get_random_question(question, total_question)

correct = 0
start_time = time.time()

for q in random_question:
    is_correct = ask_question(q)
    if is_correct:
        correct += 1
    print("-----------------------------------")

complete_time = time.time() - start_time

print("Total Questions =", total_question)
print("Correct Answers =", correct)
print("Score =", str(round((correct / total_question) * 100, 2)) + "%")
print("Time =", round(complete_time, 2), "Seconds")
