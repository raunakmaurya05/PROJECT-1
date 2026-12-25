import json 

def save_students(students):
    with open("students.json","w") as file :
        json.dump(students,file,indent=4)

def load_students():

    with open("students.json","r") as file :
        students=json.load(file) 
        return students


def add_student():
    name = input("Enter Your Name :")
    roll_no= input("Enter Student's Roll No.:")
    #Marks=int(input("Enter Students Marks :"))
    student_class=input("Enter Student_Class :")
    college=input("Enter College Name :")
    semester=input("Semester :")

    print("\n=====ENTER STUDENT MARKS====")

    linear_algebra = int( input("Enter Linear Algebra Marks :"))
    computer_organization = int( input("Enter Computer Organization Marks :"))
    dsa = int( input("Enrter DSA Marks :"))
    analog_digital = int( input("Enter Analog And Digital Marks : "))
    economics = int( input("Enter Econo,ics Marks :"))


    student={
        "name":name,
        "noll_no":roll_no,
        "student_class":student_class,
        "college":college,
        "Semester":semester,   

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
    


def view_all_students() :

    students=load_students()


    if not students :
        print("\n! Student Not Found !" )

    print("\n=====All Students=====")

    for student in students :
        print(f"Name : ",student["name"])
        print(f"Roll No : ",student["roll_no"])
        print(f"Student_Class : ",student["student_class"])
        print(f"College : ",student["college"])
        print(f"Semester : ",student["semester"]) 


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
            print("ENTER NEW DETAILS")

            name = input("Enter New Name :")
            student_class = input("Enter New Student_Class :")
            roll_no = input("Enter New Roll_no.:")
            college = input("Enter New College :")
            semester = input("Enter New Semester :")

            student["name"] = name 
            student["roll_no"] = roll_no 
            student["student_class"] = student_class
            student["college"] = college
            student["semester"] = semester

            save_students(students)

            print("\nStudent Details Updated Seccessfully!")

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
            print("Calculate Result :")
        elif choice == "7" :
            print("Show Topper :")
        elif choice =="8":
            print("Exiting Student Result Manager :")
            break

        else : 
            print("Invalid Choice Plz Try Again")

        

main_menu()
