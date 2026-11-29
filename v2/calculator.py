try:

    print("Hello! 👋 \n Welcome to the Calculator Program.")
    
    
    while True:


        num1=float(input("Enter number 1 => "))
        num2=float(input("Enter number 2 => "))

        operation = input("Choose operation (+, -, *, /, //, %, **): ")


        if operation == "+":
            print("sum :",num1 + num2)

        elif operation == "-":
            print("subtract :",num1 - num2)

        elif operation == "*":
            print("multiply :",num1 * num2)
        
        elif operation == "**":
            print("Exponent :",num1 ** num2)

        elif operation == "/":
            if num2 == 0:
                print("Error: Cannot divide by zero!")
            else:
                print("Division :",num1 / num2)

        elif  operation == "//":
            if num2 == 0:
                print("Error: Cannot divide by zero!")
            else:
                print("Integer Division :",num1 // num2)

        elif  (operation == "%" ):
            if num2 ==0 :
                print("Error: Cannot divide by zero!")
            else:
                print("Modulo: ",num1 % num2)

        else:
            print("Error: Invalid operator!")

        state = input("Do you want to perform another calculation? (yes/no):").strip().lower()

        if state == "no":
            print("Goodbye!")
            break
        elif state == "yes":
            continue
        else:
            print("")


except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Please enter valid numbers!")



# 📅 20 November 2026


# 📅 Last edited: 29 November 2026
