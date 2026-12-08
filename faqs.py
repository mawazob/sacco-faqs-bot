import json

with open("answers.json", "r", encoding="utf-8") as file:
    answers = json.load(file)

with open("keywords.json", "r", encoding="utf-8") as file:
    keywords = json.load(file)

while True:
    question = input("Ask a question (or type 'quit' to exit): ").lower()

    if question == "quit":
        print("Goodbye!")
        break

    found = False
    for topic, words in keywords.items():
        if any(word in question for word in words):
            print(answers[topic])
            found = True
            break

    if not found:
        print("Sorry, I don't have an answer for that. Please contact us directly at (0701234567).")
    