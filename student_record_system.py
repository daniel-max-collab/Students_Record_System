# Simple Student Record System by Daniel moyo

students = []  # list to store all student records


def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    course = input("Enter student course: ")

    student = {"name": name, "age": age, "course": course}
    students.append(student)
    print(f"\n✅ Student '{name}' added successfully!\n")


def view_students():
    if not students:
        print("\n⚠️ No student records found.\n")
        return

    print("\n--- All Students ---")
    for i, student in enumerate(students, start=1):
        print(f"{i}. Name: {student['name']}, Age: {student['age']}, Course: {student['course']}")
    print()


def search_student():
    search_name = input("Enter name to search: ")

    found = False
    for student in students:
        if student["name"].lower() == search_name.lower():
            print(f"\n🎯 Found: Name: {student['name']}, Age: {student['age']}, Course: {student['course']}\n")
            found = True
            break

    if not found:
        print(f"\n❌ Student '{search_name}' not found.\n")


def main():
    while True:
        print("=== Simple Student Record System ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("\n👋 Exiting program. Goodbye!")
            break
        else:
            print("\n⚠️ Invalid choice! Please try again.\n")


if __name__ == "__main__":
    main()
