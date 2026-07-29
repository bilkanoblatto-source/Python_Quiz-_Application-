print("===== PYTHON QUIZ APPLICATION =====")

questions = [
    {
        "question": "1. Which language is used for data analysis?",
        "options": ["A. Python", "B. HTML", "C. CSS", "D. XML"],
        "answer": "A"
    },
    {
        "question": "2. Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. def", "C. fun", "D. define"],
        "answer": "B"
    },
    {
        "question": "3. Which data type stores multiple values in Python?",
        "options": ["A. int", "B. float", "C. list", "D. bool"],
        "answer": "C"
    },
    {
        "question": "4. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. /*", "C. #", "D. --"],
        "answer": "C"
    },
    {
        "question": "5. Which loop is used to iterate over a sequence?",
        "options": ["A. if", "B. for", "C. switch", "D. case"],
        "answer": "B"
    }
]

score = 0

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("Correct Answer! ✅")
        score += 1
    else:
        print("Wrong Answer! ❌")
        print("Correct Answer:", q["answer"])

print("\n===== QUIZ RESULT =====")
print("Your Score:", score, "/", len(questions))

percentage = (score / len(questions)) * 100
print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Excellent Performance! 🏆")
elif percentage >= 50:
    print("Good Performance! 👍")
else:
    print("Need More Practice! 📚")