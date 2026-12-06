
# SMART QUIZ APPLICATION USING PYTHON

def show_result(name, score):

    total = 10
    incorrect = total - score
    percentage = (score / total) * 100

    print("\n========== QUIZ RESULT ==========")
    print("Student Name:", name)
    print("Total Questions:", total)
    print("Correct Answers:", score)
    print("Incorrect Answers:", incorrect)
    print("Score:", score, "/", total)
    print("Percentage:", percentage, "%")

    if percentage >= 80:
        print("Performance: Excellent")
    elif percentage >= 60:
        print("Performance: Good")
    elif percentage >= 40:
        print("Performance: Average")
    else:
        print("Performance: Needs Improvement")

    print("=================================")


def start_quiz():

    print("\n====== SMART QUIZ APPLICATION ======")

    name = input("Enter Student Name: ")

    print("\nWelcome,", name)
    print("Answer the following 10 questions.")
    print("Enter A, B, C or D.")

    questions = [
        "Which language is popular for AI development?",
        "What is the full form of CPU?",
        "Which planet is known as the Red Planet?",
        "Which keyword is used to define a function in Python?",
        "Which device is used to print documents?",
        "Which data type stores True or False?",
        "How many days are there in a leap year?",
        "Which of these is an input device?",
        "Which is the largest ocean?",
        "What is the capital of India?"
    ]

    options = [
        ["A. HTML", "B. Python", "C. CSS", "D. SQL"],
        ["A. Central Processing Unit", "B. Computer Personal Unit",
         "C. Central Program Utility", "D. Control Processing User"],
        ["A. Earth", "B. Mars", "C. Jupiter", "D. Venus"],
        ["A. function", "B. def", "C. fun", "D. define"],
        ["A. Monitor", "B. Keyboard", "C. Printer", "D. Mouse"],
        ["A. Integer", "B. String", "C. Boolean", "D. List"],
        ["A. 365", "B. 364", "C. 366", "D. 360"],
        ["A. Monitor", "B. Printer", "C. Speaker", "D. Keyboard"],
        ["A. Indian", "B. Atlantic", "C. Arctic", "D. Pacific"],
        ["A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"]
    ]

    answers = ["B", "A", "B", "B", "C",
               "C", "C", "D", "D", "B"]

    score = 0

    for i in range(10):

        print("\nQuestion", i + 1)
        print(questions[i])

        for j in range(4):
            print(options[i][j])

        user_answer = input("Enter your answer: ").upper()

        while user_answer not in ["A", "B", "C", "D"]:
            print("Invalid answer! Please enter A, B, C or D.")
            user_answer = input("Enter your answer: ").upper()

        if user_answer == answers[i]:
            print("Correct Answer!")
            score = score + 1
        else:
            print("Incorrect Answer!")
            print("Correct Answer:", answers[i])

    show_result(name, score)


# MAIN MENU

while True:

    print("\n================================")
    print("       SMART QUIZ APPLICATION")
    print("================================")
    print("1. Start Quiz")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        start_quiz()

    elif choice == "2":
        print("\nThank you for using Smart Quiz!")
        print("Have a nice day!")
        break

    else:
        print("Invalid Choice! Please try again.")
