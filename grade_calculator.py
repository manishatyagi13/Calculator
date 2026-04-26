def calculate_grade(marks):
    if 90 <= marks <= 100:
        return "A"
    elif 80 <= marks <= 89:
        return "B"
    elif 70 <= marks <= 79:
        return "C"
    elif 60 <= marks <= 69:
        return "D"
    else:
        return "F"


def get_message(grade):
    if grade == "A":
        return "Excellent work! 🎉"
    elif grade == "B":
        return "Very Good! Keep it up 👍"
    elif grade == "C":
        return "Good effort 🙂"
    elif grade == "D":
        return "You can improve 💪"
    else:
        return "Needs improvement 📚"


def main():
    name = input("Enter student name: ")

    try:
        marks = int(input("Enter marks (0-100): "))

        if marks < 0 or marks > 100:
            print("❌ Invalid input! Marks must be between 0 and 100.")
            return

        grade = calculate_grade(marks)
        message = get_message(grade)

        print("\nRESULT FOR", name.upper())
        print("Marks:", marks)
        print("Grade:", grade)
        print("Message:", message)

    except ValueError:
        print("❌ Invalid input! Please enter a number.")


if __name__ == "__main__":
    main()