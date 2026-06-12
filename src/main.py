
from datetime import date

def simple_program(x):
    print(f"My name is {x} ?")
    print(date.today)


from utils import add, subtract , multiply, divide

print('Addition: ' , add(20, 15) )
print('Subtraction: ', subtract(33, 31))

print('Multiply: ', multiply(60,3))
print('Divide: ', divide(60,0))