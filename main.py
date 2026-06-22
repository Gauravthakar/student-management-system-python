import operations

while True:
    print("\n========== Student Management System ==========")
    print("1. Add Students")
    print("2. View Students")
    print("3. Search by ID")
    print("4. Search by NAME")
    print("5. Search by COURSE")
    print("6. Update Students")
    print("7. Delete Students")
    print("8. Students Statistics")
    print("9. Sort Students")
    print("10. Exit")

    choice = input("Enter your choice : ")

    if choice == "1":
        operations.add_student()

    elif choice == "2":
        operations.view_students()

    elif choice == "3":
        operations.search_student()

    elif choice == "4":
        operations.search_student_by_name()

    elif choice == "5":
        operations.search_student_by_course()

    elif choice == "6":
        operations.update_student()

    elif choice == "7":
        operations.delete_student()

    elif choice == "8":
        operations.student_statistics()

    elif choice == "9":
        operations.sort_students()

    elif choice == "10":
        print("Exit program.")
        break

    else:
        print("Invalid choice.")