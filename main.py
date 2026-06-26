import random

subjects = [
    "The student",
    "A programmer",
    "The teacher",
    "My friend",
    "The robot"
]

verbs = [
    "writes",
    "creates",
    "learns",
    "builds",
    "tests"
]

objects = [
    "a Python project.",
    "an amazing application.",
    "new technology.",
    "a smart solution.",
    "a creative idea."
]

print("===== Natural Language Generator =====")

while True:

    print("\n1. Generate Sentence")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        subject = random.choice(subjects)
        verb = random.choice(verbs)
        obj = random.choice(objects)

        sentence = subject + " " + verb + " " + obj

        print("\nGenerated Sentence:")
        print(sentence)

    elif choice == "2":

        print("Thank you for using Natural Language Generator!")
        break

    else:
        print("Invalid choice. Please try again.")