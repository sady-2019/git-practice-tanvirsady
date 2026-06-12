
def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a*b

def divide(a,b):
    if a ==0 and b==0:
        return "Error: Zero divided by zero is undefined"
    if b==0:
        return "Error: Cannot be divided by Zero."
    return a / b
