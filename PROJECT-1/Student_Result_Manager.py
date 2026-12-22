import json 

def save_students(students):
    with open("students.json","w") as file :
        json.dump(students,file,ident=4)

def load_students():
    with open("students.json","r") as file :
        json.load(file)
        return students


def add_student():
    name = input("Enter Your Name :")
    roll_no= input("Enter Student's Roll No.:")
    #Marks=int(input("Enter Students Marks :"))
    student_class=input("Enter Class :")
    college=input("Enter College Name :")
    semester=input("Semester :")
    student={
        "name":name,
        "noll_no":roll_no,
        "class":student_class,
        "college":college,
        "Semester":semester,   
    }
    students = load_students()
    student.append(student)
    save_students(students)

    print("\n Student Added Successful")
    print(student)


def view_all_students():

    students=load_students()


    if not students :
        print("! Student Not Found "! )

    print("\n=====All Students=====")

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
            print("View All Student Selected :")
        elif choice == "3":
            print("Search Student :")
        elif choice == "4" :
            print("Update Student :")
        elif choice == "5":
            print("Delete Student:")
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

[
    {
        "name":"Raunak",
        "roll":52,
        "marks":57
    }

    {
        "name":"Raj",
        "roll":92,
        "marks":97
    }
]