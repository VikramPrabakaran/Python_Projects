import calc as ca


def calculator(num1,num2,operation):
    
    match operation:
        case "+" | "add":
            return ca.add(num1,num2)
        case "-" | "subtract":
            return ca.subtract(num1,num2)
        case "*" | "multiply":
            return ca.multiply(num1,num2)
        case "/" | "divide":
            return ca.divide(num1,num2)
        case _:
            return "Invalid operation"

    

def main():

    num1 = int(input("Enter the num 1: "))
    num2 = int(input("Enter the num 2: "))
    operation = input("Enter the operation '(+,-,*,/): ")

    print(calculator(num1,num2,operation))
    print("-" *30)


if __name__ == "__main__":
    main()