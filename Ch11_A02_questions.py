# Practice on methods that uses lists

def getting_to_know_you(questions):
    answers = [] # create a list to store the user's answers
    print("Please answer the following questions:")
    for question in questions:
        answers.append(input(question))
    return answers


def print_question_with_answer(questions, answers):
     print("\nThe following are those questions, and your answers:")
     for i in range(len(questions)):
         print(questions[i], answers[i])


def more_getting_to_know_you(moreQuestions):
    moreAnswers = [] # create a list to hold more answers
    print("\nPlease answer the following questions using only a y or n:")
    for i in range(len(moreQuestions)):
        answer = input(moreQuestions[i])
        if answer == "y":
            moreAnswers.append(True)
        elif answer == "n":
           moreAnswers.append(False)
        else: # or any other value
            print("Only y or n is allowed.")
    return moreAnswers


def print_question_with_true_answer(moreQuestions, moreAnswers):
    print("\nThe following are questions you answered true to:")
    for i in range(len(moreQuestions)):
        if moreAnswers[i] == True:
            print(moreQuestions[i], moreAnswers[i])


def print_question_with_false_answer(moreQuestions, moreAnswers):
    print("\nThe following are questions you answered false to:")
    for i in range(len(moreQuestions)):
        if moreAnswers[i] == False:
            print(moreQuestions[i], moreAnswers[i])
 

questions = ["What makes you laugh the most?", "Who is your hero?", "If you could only eat one meal for the rest of your life, what would it be?", "Would you rather ride a bike, ride a horse, or drive a car?", "What did you want to be when you were small?", "What really makes you angry?", "What was your favorite vacation?", "How many pairs of shoes do you own?" ]
answers = getting_to_know_you(questions)
print_question_with_answer(questions, answers)

moreQuestions = ["Do you enjoy going to school?", "Have you ever buried a time capsule?", "Do you have a secret talent?", "Do you belive in aliens?", "Do you have a sister or brother?", "Are you afraid of small spaces?", "Can you speak another language?", "Have you ever met a celebrity?"]
moreAnswers = more_getting_to_know_you(moreQuestions)
print_question_with_true_answer(moreQuestions,moreAnswers)
print_question_with_false_answer(moreQuestions,moreAnswers)