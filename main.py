def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"


def add_student():
    name = input("Enter student name: ")
    marks1 = int(input("Enter marks for Subject 1: "))
    marks2 = int(input("Enter marks for Subject 2: "))
    marks3 = int(input("Enter marks for Subject 3: "))

    total = marks1 + marks2 + marks3
    average = total / 3
    grade = calculate_grade(average)

    with open("students.txt", "a") as file:
        file.write(f"{name},{total},{average},{grade}\n")

    print("Student added successfully!\n")


def view_students():
    try:
        with open("students.txt", "r") as file:
            data = file.readlines()
            print("\nStudent Records:")
            for line in data:
                name, total, average, grade = line.strip().split(",")
                print(f"Name: {name}, Total: {total}, Average: {average}, Grade: {grade}")
    except FileNotFoundError:
        print("No records found.\n")


while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")