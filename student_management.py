def main():
    students={

    }

    def register_student():
        start=int(input("Starting number: "))
        while start<0 :
            print("Starting number cannot be below 0")
            start=int(input("Starting number: "))

        end=int(input("Ending number: "))
        while start > end:
            print("Ending number must be greatr than or equal to starting number.")
            end=int(input("Ending number: "))

        for i in range (start, end+1):
            name=input("What's your name? ").strip().title()
            age=int(input("How old are you? "))
            students[i]={"name":name,"age":age}

        print(f"total students: {len(students)}")

    
    def search_student():
        student_id=int(input("ENTER STUDENT ID: "))

        if student_id in students:
            print(f"Name: {students[student_id]['name']}")
            print(f"Age: {students[student_id]['age']}")
        else:
            print("STUDENT NOT FOUND")


    def update_student():
        check_id=int(input("CHECK STUDENT ID: "))

        if check_id in students:
            new_name=input("ENTER NEW NAME: ").strip().title()
            students[check_id]['name']= new_name
            new_age=int(input(" ENTER NEW AGE: "))
            students[check_id]['age']= new_age
            print("STUDENTS UPDATE SUCCESSFULLY!")
        else:
            print(" STUDENT NOT FOUND ")


    def delete_student():
        student_id = int(input("ENTER STUDENT ID: "))

        if student_id in students:
            print(students[student_id])

            confirm=input("Are you sure you want to delete this student? (yes/no) ").lower()
            if confirm== "yes":
                students.pop(student_id)
                print("Student deleted successfully!")
            else:
                print("Students deletetion cancled.")


    def display_students():

        if not students:
            print("No student registered.")
            return

        for student_id, details in students.items():
            print(f"ID: {student_id}")
            print(f"Name: {details['name']}")
            print(f"Age: {details['age']}")
            print("------------")

    while True:
        print("\n ======STUDENTS MANAGMNET SYSTEM======")
        print("1. Register student")
        print("2. Search student")
        print("3. Update student")
        print("4. Delete student")
        print("5. Display all student")
        print("6. Exit")

        choice=input(" Choose an option: ")
        if choice== "1":
            register_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            display_students()
        elif choice == "6":
            break
        else:
            print("Invalid number, Please try again: ")


main()