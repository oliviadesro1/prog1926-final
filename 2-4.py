# PROBLEM 4: STUDENT GRADE MANAGER
# Write a program that manages student names and grades.

# Requirements:
# 1. Create an empty 2D list to store student information.
# 2. Display a menu with the following options:
#    - Add a student.
#    - Display all students.
#    - Search for a student.
#    - Calculate the class average.
#    - Display the highest grade.
#    - Exit.
# 3. When adding a student:
#    - Ask for their name.
#    - Ask for their grade (0-100).
#    - Store both values in the 2D list.
# 4. When displaying students, use nested loops to display their information.
# 5. When searching, ask for a student's name and display their grade if found.
# 6. Calculate the class average using a loop.
# 7. Display the student with the highest grade.

students = [["Olivia", 88],["John", 99]]

def add_student(name, grade):
    students.append([name, grade])
    return students

while True:
    print("---MENU---")
    print("Enter (1) to add a student\nEnter (2) to display all students\nEnter (3) to search for a student")
    print("Enter (4) to calculate class average\nEnter (5) to display highest grade\nEnter (6) to exit")

    try:
        user_input = int(input("Enter your selection: "))
        match user_input:
            case 1:
                student_name = input("Enter student name: ")
                student_grade = input("Enter student grade: ")
                add_student(student_name, student_grade)

            case 2:
                print()

                for student in students:
                    for item in student:
                        print(item, end=" ")

                    print()
                
                print()

            case 3:
                found = False
                search_name = input("Enter name to search for: ")

                for student in students:
                    if student[0].lower() == search_name.lower():
                        found = True
                        print(f"Student name: {student[0]}")
                        print(f"Student grade: {student[1]}")

                if not found:
                    print("Student not found.")

            case 4:
                sum = 0
                count = 0
                for student in students:
                    sum += student[1]
                    count += 1

                average = sum / count
                
                print(f"The average grade is {average:.2f}%")

            case 6:
                print("Exiting...")
                break
                    
                    
    except ValueError:
        print("Please enter 1 through 6.\n")
        continue

    except KeyboardInterrupt:
        print("\nExiting...")
        break

    except Exception as e:
        print(f"Something else went wrong: {e}")