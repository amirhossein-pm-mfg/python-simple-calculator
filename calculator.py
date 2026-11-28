try:

    num1=int(input("Enter number 1 => "))
    num2=int(input("Enter number 2 => "))

    operation = input("Choose operation (+, -, *, /, //, %, **): ")


    if operation == "+":
        print("sum :",num1 + num2)

    elif operation == "-":
        print("subtract :",num1 - num2)

    elif operation == "*":
        print("multiply :",num1 * num2)
    
    elif operation == "**":
        print("Exponent :",num1 ** num2)

    elif num2 != 0 and operation == "/":
        print("Division :",num1 / num2)

    elif num2 != 0 and operation == "//":
        print("Integer Division :",num1 // num2)

    elif  (operation == "%" ):
        print("Modulo: ",num1 % num2)
    
    elif num2 == 0  and (operation == "//" or operation == "/"):
        print("Error: Cannot divide by zero!")

    else:
        print("Error: Invalid operator!")

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Letters cannot be used!")



# 📅 20 November 2026
