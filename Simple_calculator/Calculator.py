def calculator():
    while True:
        print("Simple Calculator")
        print("1.Addition")
        print("2.Subraction")
        print("3.Multiplication")
        print("4.Division")
        print("5.Modulus")
        print("6.Exponent")
        print("7.exit")
        choice = input("Enter the choice from 1-7:")
        if choice == "7":
            print("Thanks for using calculator")
            break
        if choice not in ["1","2","3","4","5","6"]:
            print("Invalid choice.Please try again")
            continue
        try:
            num1 = float(input("Enter the first number:"))
            num2 = float(input("Enter the second number:"))

            if choice=="1":
                print("Result:",num1+num2)
            elif choice == "2":
                print("Result:",num1-num2)
            elif choice == "3":
                print("Result:",num1*num2)
            elif choice == "4":
                if num2 ==0:
                    print("Error:Cannot divide by zero")
                else:
                    print("Result:",num1/num2)
            elif choice == "5":
                print("Result:",num1%num2)
            else:
                print("Result:",num1**num2)
        except ValueError:
            print("Please enter valid  numbers")
calculator()