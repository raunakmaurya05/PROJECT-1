def add(a,b):
    result = a + b 
    return result 

def sub(a,b) :
    result = a - b
    return result 


def multi(a,b) :
    result = a * b 
    return result

def div(a,b) :
    try :
        result = a / b 
        return result

    except ZeroDivisionError :
        print("Cannot Divide By Zero !")
        return None 

def get_valid_number(message) :
    while True :

        try :
            number = int(input(message))
            return number
        except ValueError :
            print("Please Enter A Valid Number!")

    
def main():

    while True:

        print("\n===== Simple Calculator =====")

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        try:
            choice = int(input("Enter Your choice: "))
        except ValueError :
            print("Please Enter a Valid number ")
            continue

        if choice == 5:
            print("Calculator Closed!")
            break

        elif choice == 1:

            try :
                a = get_valid_number("Enter 1st No.: ")
            except ValueError :
                print("Please Enter A Valid Number")


            try :
                b = get_valid_number("Enter 2nd No.: ")
            except ValueError :
                print("Please Enter A Valid number")


            result = add(a, b)
            print(result)

        elif choice == 2:
            try :
                a = get_valid_number("Enter 1st No.: ")
            except ValueError :
                print("Please Enter A Valid Number")

           
            try :
                b = get_valid_number("Enter 2nd No.: ")
            except ValueError :
                print("Please Enter A Valid number")

            result = sub(a,b)
            print(result)
              

        elif choice == 3:
            try :
                a = get_valid_number("Enter 1st No.: ")
            except ValueError :
                print("Please Enter A Valid Number")
        
        
            try :
                b = get_valid_number("Enter 2nd No.: ")
            except ValueError :
                print("Please Enter A Valid number")

        elif choice == 4:
            try :
                a = get_valid_number("Enter 1st No.: ")
            except ValueError :
                print("Please Enter A Valid Number")
        
        
            try :
                b = get_valid_number("Enter 2nd No.: ")
            except ValueError :
                print("Please Enter A Valid number")
        else:
            print("Invalid Choice!")


main()


