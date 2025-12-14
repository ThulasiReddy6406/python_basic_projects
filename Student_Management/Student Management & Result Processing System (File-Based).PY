def load_data():
    students = []
    try:
        with open("students.txt", "r") as f:
            for line in f:
                data = eval(line.strip())

                # DEFENSIVE CHECK
                if isinstance(data, dict):
                    students.append(data)
                else:
                    print("Skipped invalid data:", data)

    except FileNotFoundError:
        pass

    return students

def add_student(students):
    roll = int(input("Enter roll: "))
    name = input("Enter name: ")
    students.append({"roll": roll, "name": name})
def update_student(students):
    roll = int(input("Enter roll to update: "))
    for s in students:
        if s["roll"] == roll:
            s["name"] = input("Enter new name: ")
            s["roll"] = int(input("Enter new roll: "))
            print("Student updated")
            return
    print("Student not found")
def delete_student(students):
    roll = int(input("Enter roll to delete: "))
    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student deleted")
            return
    print("Student not found")
def save_data(students):
    with open("students.txt", "w") as f:
        for student in students:
            f.write(str(student) + "\n")
def menu():
    students = load_data()   # LOAD once

    while True:
        print("\n1. Add")
        print("2. Update")
        print("3. Delete")
        print("4. Exit")
        print("5. Show Students")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student(students)
            save_data(students)

        elif choice == "2":
            update_student(students)
            save_data(students)

        elif choice == "3":
            delete_student(students)
            save_data(students)

        elif choice == "4":
            print("Exiting...")
            break

        elif choice == "5":
            print(students)

        else:
            print("Invalid choice")
menu()