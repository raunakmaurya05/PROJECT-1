import json


def save_students(students):
    with open("students.json","w") as file :
        json.dump(students,file,indent=4)

def load_students():

    with open("students.json","r") as file :
        students=json.load(file) 
        return students


def get_valid_input(messege):

    while True :

        value = input(messege).strip()

        if value == "":
            print("Input Cannot Be Empty ! Try again.")

        else:
            return value 


def get_valid_marks(subject):

    while True :

        try :
            marks = int(input(f"Enter {subject}marks:").strip())

            if 0 <= marks <= 100 :
                return marks 

            else :
                print("Marks must be between 0 and 100!")

        except ValueError:
            print("Please enter numbers only!")


def add_student():
    name = get_valid_input("Enter Student Name :")

    while True :
        roll_no = get_valid_input("Enter Roll No.:")

        students = load_students()
        duplicate = False 

        for student in students :
            if student.get("roll_no") == roll_no :
                duplicate = True 
                break 

        if duplicate :
            print ("\n This Roll Number already belongs to another student! ")
            print("Please Enter a different Rolll Number")

        else :
            break


    #Marks=int(input("Enter Students Marks :"))
    student_class = get_valid_input("Enter Student_Class :")
    college = get_valid_input("Enter College Name :")
    semester = get_valid_input("Semester :")

    print("\n=====ENTER SUBJECT MARKS====")

    linear_algebra = get_valid_marks("Linear Algebra")
    computer_organization = get_valid_marks("Computer Organization")
    dsa = get_valid_marks("DSA")
    analog_digital = get_valid_marks("Analog And Digital")
    economics = get_valid_marks("Economics")


    student={
        "name":name,
        "roll_no":roll_no,
        "student_class":student_class,
        "college":college,
        "semester":semester,   

        "marks" :{
            "Linear Algebra" : linear_algebra,
            "Computer Organization" : computer_organization,
            "DSA" : dsa,
            "Analog And Digital" : analog_digital,
            "Economics" : economics,

        }
    }
    students = load_students()
    students.append(student)
    save_students(students)

    print("\n Student Added Successful")


def calculate_result():

    print("\n===== CALCULATE RESULT =====")

    roll_no = input("Enter Student Roll Number :")

    students = load_students()

    for student in students :

        if student["roll_no"] == roll_no :
            if "marks" not in student :
                print("Makrs not Avilable!")
                return 

            marks = student["marks"]

            total = sum(marks.values())

            percentage = (total/500) * 100 

            if percentage >=  90:
                grade = "A+"

            elif percentage >= 80 :
                grade = "A"

            elif percentage >= 70 :
                grade = "B"

            elif percentage >= 60 :
                grade = "C"

            elif percentage >= 40:
                grade = "D"

            else :
                grade = "F"

            if all(mark >= 33 for mark in marks.values()):
                status = "PASS"

            else :
                status = "FAIL"

            print("\n ===== STUDENT RESULT ====")

            print(f"Name: {student['name']}")
            print(f"Roll Number: {student['roll_no']}")
            print(f"Total Marks: {total}/500")
            print(f"Percentage: {percentage:.2f}%")
            print(f"Grade: {grade}")
            print(f"Result:{status}")

            return

    print("Student NOt Found! ")


def show_topper():

    print("\n==== STUDENT TOPPER ====")

    students = load_students()

    if not students:
        print("No Student Record Found!")
        return 

    toppers = []
    highest_marks = -1 

    for student in students :

        if "marks" not in student:
            continue 

        total = sum(student["marks"].values())

        if total > highest_marks:
            highest_marks = total 
            topper = [student]

        elif total == highest_marks :
            toppers.append(student)

    if not toppers :
        print("No Marks Record Found!")
        return 

    percentage = (highest_marks / 500) * 100

    print("\n ==== TOPPER DETAIL ====")

    for topper in toppers :

        print(f"Name :{topper['name']}")
        print(f"Roll No :{topper['roll_no']}")
        print(f"Total Marks:{highest_marks}/500")
        print(f"Percentage:{percentage:.2f}%")
        


def view_all_students() :

    students=load_students()


    if not students :
        print("\n! Student Not Found !" )

    print("\n=====All Students=====")

    for student in students :
        print(f"Name : {student['name']}")
        print(f"Roll No : {student['roll_no']}")
        print(f"Student_Class : {student['student_class']}")
        print(f"College : {student['college']}")
        print(f"Semester : {student['semester']}") 
        print()
        print("-" * 35)
        print()


def search_student(): 

        print("\n===SEARCH STUDENT===")

        roll_no = input("Enter Student Roll No. :")

        students = load_students()

        for student in students:

            if student["roll_no"] == roll_no:

                print(f"Name : {student['name']}")
                print(f"Roll No : {student['roll_no']}")
                print(f"Student_Class : {student['student_class']}")
                print(f"College : {student['college']}")
                print(f"Semester : {student['semester']}")

                return
            
        print("\n! Student Not Found !")

def update_student():
    print("\n==== Update Student ====")

    roll_no = input("Enter Student Roll Number :")

    students = load_students()

    for student in students :

        if student["roll_no"] == roll_no:
            print("\n Student Found !")

            print("\n1. Update Student Details ")

            print("2 Update Subject Marks ")

            choice = input("Enter Your Choice :")

            if choice == "1" :

                print("ENTER NEW DETAILS")

                name = get_valid_input("Enter New Name :")
                student_class = get_valid_input("Enter New Student_Class :")
                roll_no = get_valid_input("Enter New Roll_no.:")
                college = get_valid_input("Enter New College :")
                semester = get_valid_input("Enter New Semester :")

                student["name"] = name 
                student["roll_no"] = roll_no 
                student["student_class"] = student_class
                student["college"] = college
                student["semester"] = semester

                save_students(students)

                print("\nStudent Details Updated Seccessfully!")

                return

            elif choice == "2" :

                if "marks" not in student :
                    print("Marks not Available!")
                    return

                marks = student["marks"]

                print("\n==== Subject Marks =====")

                subjects = list(marks.keys())

                for i, subject in enumerate(subjects, start=1):
                    print(f"{i}. {subject}: {marks[subject]}")

                while True :
                    selected_subject = input("\nEnter Subject Name :").strip().title()

                    if selected_subject in marks :
                        break

                    else:
                        print("Invalid Subject Name !")
                        print("Pease Enter a Valid Subject Name.")

                new_marks =  get_valid_marks(selected_subject)

                marks[selected_subject] = new_marks 

                save_students(students)
                print("\nMarks Updated")

                return
            else:
                print("Invalid Choice!")
                return 


    print("\nStudent Not Found!")


def delete_student():

    print("\n====Delete Student====")

    roll_no = input("Enter Student Roll_no.:")

    students = load_students()

    for student in students :

        if student["roll_no"] == roll_no :

            print("\n Student found!")
            print(f"Name:{student['name']}")

            confirm = input("Are You Sure You Want to Delete? (yes/no): ") 

            if confirm.lower() == "yes" :

                students.remove(student)

                save_students(students)

                print("\nStudent Deleted Successfully!")

            else :

                print("\n Deletion Cancelled!")

            return 

    print("\nStudent Not Found!")



def main_menu():
    while True:
    #menu 
        print("===Student Result Manager===")
        print("1.Add Student")
        print("2.View all Students")
        print("3.Search Student")
        print("4.Update Student")
        print("5.Delete Student")
        print("6.Calculate Result")
        print("7.Show Topper")
        print("8.Exit")

        #Take Choice
        choice = input("Enter Your choice : ")
    # print("Your choice is : ",choice)
        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            search_student()
        elif choice == "4" :
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6" :    
            calculate_result()
        elif choice == "7" :
            show_topper()
        elif choice =="8":
            print("Exiting Student Result Manager :")
            break

        else : 
            print("Invalid Choice Plz Try Again")

        

main_menu()
