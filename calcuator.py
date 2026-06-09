while True:
    firstNumber = input("Please Enter First Number: ")
    secondNumber = input("Please Enter Second Number: ")
    Sign_to_calcu = input("Enter Sign (+ - * /) or q to quit: ")

    if Sign_to_calcu == "q":
        print("Goodbye")
        break

    try:
        userInput = float(firstNumber)
        userInput2 = float(secondNumber)

        if Sign_to_calcu == "+":
            result = userInput + userInput2
        elif Sign_to_calcu == "-":
            result = userInput - userInput2
        elif Sign_to_calcu == "*":
            result = userInput * userInput2
        elif Sign_to_calcu == "/":
            result = userInput / userInput2
        else:
            print("Invalid operator")
            continue

        # CLEAN OUTPUT
        if result.is_integer():
            print(int(result))
        else:
            print(result)

    except ValueError:
        print("Please enter numbers only")