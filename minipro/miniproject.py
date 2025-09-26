questions = {
    'What is the capital of France?': ['Paris', 'London', 'Berlin'],
    'Which planet is known as the Red Planet?': ['Earth', 'Mars', 'Jupiter'],
    'What is 2 + 2?': ['3', '4', '5']
}
answers = [
    ['What is the capital of France?', 'Paris'],
    ['Which planet is known as the Red Planet?', 'Mars'],
    ['What is 2 + 2?', '4']
]
answer_dict = {q: a for q, a in answers}
score = 0
for question, options in questions.items():
    print("\n" + question)
    for i, option in enumerate(options, 1):
        print(str(i) + ". " + option)
    user_choice = int(input("Enter option number: "))
    user_answer = options[user_choice - 1]
    if user_answer == answer_dict.get(question):
        print("Correct")
        score += 1
    else:
        print("Wrong Correct answer is: " + answer_dict[question])
print(f"\nYour total score is: {score} out of {len(questions)}")
