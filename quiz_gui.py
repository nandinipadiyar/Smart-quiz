
import tkinter as tk

root = tk.Tk()
root.title("Smart Quiz Application")
root.geometry("650x600")
root.configure(bg="#EAF3F8")

questions = [
    "Which language is popular for AI development?",
    "What is the full form of CPU?",
    "Which planet is known as Red Planet?",
    "Which keyword defines a function in Python?",
    "Which device is used to print documents?",
    "Which data type stores True or False?",
    "How many days are there in a leap year?",
    "Which is an input device?",
    "Which is the largest ocean?",
    "What is the capital of India?"
]

options = [
    ["HTML", "Python", "CSS", "SQL"],
    ["Central Processing Unit", "Computer Personal Unit",
     "Central Program Utility", "Control Processing User"],
    ["Earth", "Mars", "Jupiter", "Venus"],
    ["function", "def", "fun", "define"],
    ["Monitor", "Keyboard", "Printer", "Mouse"],
    ["Integer", "String", "Boolean", "List"],
    ["365", "364", "366", "360"],
    ["Monitor", "Printer", "Speaker", "Keyboard"],
    ["Indian", "Atlantic", "Arctic", "Pacific"],
    ["Mumbai", "New Delhi", "Kolkata", "Chennai"]
]

answers = [1, 0, 1, 1, 2, 2, 2, 3, 3, 1]

score = 0
number = 0
name = ""

# Heading
heading = tk.Label(
    root, text="SMART QUIZ APPLICATION",
    font=("Arial", 22, "bold"),
    bg="#EAF3F8", fg="#1B4965"
)
heading.pack(pady=20)

# Student Name
name_label = tk.Label(
    root, text="Enter Your Name:",
    font=("Arial", 13), bg="#EAF3F8"
)
name_label.pack()

name_entry = tk.Entry(root, font=("Arial", 13))
name_entry.pack(pady=10)

# Welcome Message
welcome_label = tk.Label(
    root, text="",
    font=("Arial", 13, "bold"),
    bg="#EAF3F8", fg="#1B4965"
)
welcome_label.pack(pady=5)

# Question
question_label = tk.Label(
    root, text="",
    font=("Arial", 14),
    bg="#EAF3F8",
    wraplength=550
)
question_label.pack(pady=20)

# Options
option_frame = tk.Frame(root, bg="#EAF3F8")
option_buttons = []

for i in range(4):
    button = tk.Button(
        option_frame,
        text="",
        width=45,
        font=("Arial", 11),
        bg="#BFD7EA",
        command=lambda x=i: check_answer(x)
    )
    button.pack(pady=5)
    option_buttons.append(button)

# Incorrect Answer Message
incorrect_label = tk.Label(
    root, text="",
    font=("Arial", 12, "bold"),
    bg="#EAF3F8", fg="red"
)

# Correct Answer Message
correct_label = tk.Label(
    root, text="",
    font=("Arial", 12, "bold"),
    bg="#EAF3F8", fg="green"
)

# Performance
performance_label = tk.Label(
    root, text="",
    font=("Arial", 14, "bold"),
    bg="#EAF3F8", fg="#1B4965"
)

# Start Quiz
def start_quiz():

    global name, score, number

    name = name_entry.get()

    if name == "":
        incorrect_label.config(text="Please enter your name!")
        incorrect_label.pack(pady=5)
        return

    incorrect_label.pack_forget()

    score = 0
    number = 0

    name_label.pack_forget()
    name_entry.pack_forget()
    start_button.pack_forget()

    welcome_label.config(text="Welcome, " + name)

    show_question()


# Show Question
def show_question():

    if number < 10:

        question_label.config(
            text="Question " + str(number + 1) +
            " of 10\n\n" + questions[number]
        )

        incorrect_label.pack_forget()
        correct_label.pack_forget()
        next_button.pack_forget()

        option_frame.pack(pady=5)

        for i in range(4):
            option_buttons[i].config(
                text=["A. ", "B. ", "C. ", "D. "][i]
                + options[number][i],
                state="normal"
            )

    else:
        show_result()


# Check Answer
def check_answer(choice):

    global score

    if choice == answers[number]:

        score = score + 1

        incorrect_label.config(text="")
        correct_label.config(text="Correct Answer!")

    else:

        incorrect_label.config(text="Incorrect Answer!")

        correct_label.config(
            text="Correct Answer: " +
            options[number][answers[number]]
        )

    for button in option_buttons:
        button.config(state="disabled")

    # Show messages below options
    incorrect_label.pack(pady=5)
    correct_label.pack(pady=5)

    if number == 9:
        next_button.config(
            text="Show Result",
            command=show_result
        )
    else:
        next_button.config(
            text="Next Question",
            command=next_question
        )

    next_button.pack(pady=10)


# Next Question
def next_question():

    global number

    number = number + 1
    show_question()


# Final Result
def show_result():

    total = 10
    incorrect = total - score
    percentage = (score / total) * 100

    question_label.config(text="QUIZ COMPLETED!")

    option_frame.pack_forget()
    incorrect_label.pack_forget()
    correct_label.pack_forget()
    next_button.pack_forget()

    result_text = (
        "Student Name: " + name +
        "\nTotal Questions: 10" +
        "\nCorrect Answers: " + str(score) +
        "\nIncorrect Answers: " + str(incorrect) +
        "\nScore: " + str(score) + "/10" +
        "\nPercentage: " + str(percentage) + "%"
    )

    incorrect_label.config(
        text=result_text,
        fg="black"
    )
    incorrect_label.pack(pady=10)

    if percentage >= 80:
        performance = "Excellent"
    elif percentage >= 60:
        performance = "Good"
    elif percentage >= 40:
        performance = "Average"
    else:
        performance = "Needs Improvement"

    performance_label.config(
        text="Performance: " + performance
    )
    performance_label.pack(pady=10)

    play_button.pack(pady=5)
    exit_button.pack(pady=5)


# Play Again
def play_again():

    global score, number

    score = 0
    number = 0

    incorrect_label.pack_forget()
    correct_label.pack_forget()
    performance_label.pack_forget()
    play_button.pack_forget()
    exit_button.pack_forget()

    next_button.pack_forget()

    welcome_label.config(text="Welcome, " + name)

    next_button.config(
        text="Next Question",
        command=next_question
    )

    show_question()


# Exit
def exit_app():
    root.destroy()


# Buttons
start_button = tk.Button(
    root, text="Start Quiz",
    command=start_quiz,
    font=("Arial", 13, "bold"),
    bg="#1B4965", fg="white"
)
start_button.pack(pady=15)

next_button = tk.Button(
    root, text="Next Question",
    font=("Arial", 12),
    bg="#1B4965", fg="white"
)

play_button = tk.Button(
    root, text="Play Again",
    command=play_again,
    bg="#1B4965", fg="white"
)

exit_button = tk.Button(
    root, text="Exit",
    command=exit_app,
    bg="#D9534F", fg="white"
)

root.mainloop()

