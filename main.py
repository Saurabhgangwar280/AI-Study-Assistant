questions = [
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. func", "B. define", "C. def", "D. function"],
        "answer": "C"
    },
    {
        "question": "Which operator is used for exponentiation in Python?",
        "options": ["A. ^", "B. **", "C. //", "D. %"],
        "answer": "B"
    },
    {
        "question": "Which function is used to take input from the user?",
        "options": ["A. print()", "B. scanf()", "C. input()", "D. cin"],
        "answer": "C"
    },
    {
        "question": "Which data type is immutable in Python?",
        "options": ["A. List", "B. Dictionary", "C. Set", "D. Tuple"],
        "answer": "D"
    },
    {
        "question": "Which keyword is used to create a class in Python?",
        "options": ["A. object", "B. class", "C. define", "D. struct"],
        "answer": "B"
    },
    {
        "question": "Which loop is used when the number of iterations is known?",
        "options": ["A. while", "B. infinite", "C. nested", "D. for"],
        "answer": "D"
    },
    {
        "question": "Which function is used to find the length of a list or string?",
        "options": ["A. size()", "B. count()", "C. len()", "D. length()"],
        "answer": "C"
    },
    {
        "question": "Which keyword is used for exception handling?",
        "options": ["A. catch", "B. try", "C. error", "D. final"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to create a generator?",
        "options": ["A. return", "B. next", "C. yield", "D. generate"],
        "answer": "C"
    },
    {
        "question": "Which library is commonly used for web scraping in Python?",
        "options": ["A. NumPy", "B. BeautifulSoup", "C. Tkinter", "D. Pandas"],
        "answer": "B"
    }
]

score = 0

print("===================================")
print("      AI STUDY ASSISTANT")
print("===================================")

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("✅ Correct!")
        score += 1
    else:
        print("❌ Wrong!")
        print("Correct Answer:", q["answer"])

print("\n===================================")
print("           FINAL RESULT")
print("===================================")

print("Your Score:", score, "/", len(questions))

percentage = (score / len(questions)) * 100

print("Percentage:", percentage, "%")

if percentage >= 80:
    print("🔥 Excellent Work!")
elif percentage >= 50:
    print("👍 Good Job!")
else:
    print("📘 Keep Practicing!")