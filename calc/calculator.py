# calculator 
def add (x, y):
    return x+y

def subtract (x, y):
    return x - y


def multiply(x, y):
    return x * y

def divide (x, y):
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Choose operation (+, -, *, /): ")

result = operations[operation](num1, num2)

print("Result:", result)
        


