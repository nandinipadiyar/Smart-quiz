
while True:

    print("\n1. Start Quiz")
    print("2. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        print("\n===== SMART QUIZ APPLICATION =====")

        name = input("Enter your name: ")

        print("\nWelcome,", name)
        print("\nChoose the correct option ")

        score = 0

        # Question 1
        print("\nQ 1. Which language is popular for AI development?")
        print("A. HTML")
        print("B. Python")
        print("C. CSS")
        print("D. SQL")

        ans = input("Your Answer: ").upper()

        if ans == "B":
            print("Correct Answer!")
            score = score + 1
        else:
            print("Incorrect Answer!")
            print("Correct Answer: B")

        # Question 2
        print("\nQ 2. What is the full form of CPU?")
        print("A. Central Processing Unit")
        print("B. Computer Personal Unit")
        print("C. Central Program Utility")
        print("D. Control Processing User")

        ans = input("Your Answer: ").upper()

        if ans == "A":
            print("Correct Answer!")
            score = score + 1
        else:
            print("Incorrect Answer!")
            print("Correct Answer: A")

        # Question 3
        print("\nQ 3. Which planet is known as the Red Planet?")
        print("A. Earth")
        print("B. Mars")
        print("C. Jupiter")
        print("D. Venus")

        ans = input("Your Answer: ").upper()

        if ans == "B":
            print("Correct Answer!")
            score = score + 1
        else:
            print("Incorrect Answer!")
            print("Correct Answer: B")

        # Question 4
        print("\nQ 4. Which keyword is used to define a function?")
        print("A. function")
        print("B. def")
        print("C. fun")
        print("D. define")

        ans = input("Your Answer: ").upper()

        if ans == "B":
            print("Correct Answer!")
            score = score + 1
        else:
            print("Incorrect Answer!")
            print("Correct Answer: B")

        # Question 5
        print("\nQ 5. Which device is used to print documents?")
        print("A. Monitor")
        print("B. Keyboard")
        print("C. Printer")
        print("D. Mouse")

        ans = input("Your Answer: ").upper()

        if ans == "C":
            print("Correct Answer!")
            score = score + 1
        else:
            print("Incorrect Answer!")
            print("Correct Answer: C")

        # Question 6
        print("\nQ 6. Which data type stores True or False?")
        print("A. Integer")
        print("B. String")
        print("C. Boolean")
        print("D. List")

        ans = input("Your Answer: ").upper()

        if ans == "C":
            print("Correct Answer!")
            score = score + 1
        else:
            print("Incorrect Answer!")
            print("Correct Answer: C")

        # Question 7
        print("\nQ 7. How many days are there in a leap year?")
        print("A. 365")
        print("B. 364")
        print("C. 366")
        print("D. 360")

        ans = input("Your Answer: ").upper()

        if ans == "C":
            print("Correct Answer!")
            score = score + 1
        else:
            print("Incorrect Answer!")
            print("Correct Answer: C")

        # Question 8
        print("\nQ 8. Which of these is an input device?")
        print("A. Monitor")
        print("B. Printer")
        print("C. Speaker")
        print("D. Keyboard")

        ans = input("Your Answer: ").upper()

        if ans == "D":
            print("Correct Answer!")
            score = score + 1
        else:
            print("Incorrect Answer!")
            print("Correct Answer: D")

        # Question 9
        print("\nQ 9. Which is the largest ocean?")
        print("A. Indian")
        print("B. Atlantic")
        print("C. Arctic")
        print("D. Pacific")

        ans = input("Your Answer: ").upper()

        if ans == "D":
            print("Correct Answer!")
            score = score + 1
        else:
            print("Incorrect Answer!")
            print("Correct Answer: D")

        # Question 10
        print("\nQ 10. What is the capital of India?")
        print("A. Mumbai")
        print("B. New Delhi")
        print("C. Kolkata")
        print("D. Chennai")

        ans = input("Your Answer: ").upper()

        if ans == "B":
            print("Correct Answer!")
            score = score + 1
        else:
            print("Incorrect Answer!")
            print("Correct Answer: B")

        # Result
        total = 10
        incorrect = total - score
        percentage = (score / total) * 100

        print("\n========== QUIZ RESULT ==========")

        print("Student Name:", name)
        print("Total Questions:", total)
        print("Correct Answers:", score)
        print("Incorrect Answers:", incorrect)
        print("Final Score:", score, "/", total)
        print("Percentage:", percentage, "%")

        if percentage >= 80:
            print("Performance: Excellent!")
        elif percentage >= 60:
            print("Performance: Good!")
        elif percentage >= 40:
            print("Performance: Average!")
        else:
            print("Performance: Needs Improvement!")

        print("=================================")

    elif choice == "2":

        print("\nThank you for using Smart Quiz!")
        break

    else:
        print("\nInvalid Choice! Please try again.")
