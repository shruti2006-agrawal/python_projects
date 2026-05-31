while True:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    print("Choose Operation: +, -, *, /, avg")
    op = input("Enter Operation: ")

    if op == "+":
        print("Result:", num1 + num2)
    elif op == "-":
        print("Result:", num1 - num2)
    elif op == "*":
        print("Result:", num1 * num2)
    elif op == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot by zero")
    elif op == "avg":
            print("Result:", (num1+num2)/2)
    else:
            print("Invalid Operator")

    choice = input("Do you want to continue? yes/no: ").lower()
    if choice == "no":
        break