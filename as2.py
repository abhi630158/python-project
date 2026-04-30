def arithmetic_operations(a, b):
    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    
    if b != 0:
        print("Division:", a / b)
    else:
        print("Division: Cannot divide by zero")


arithmetic_operations(10, 5)



def inc_dec(n):
    n+=1
    print(f"after increment:{n}")
    n-=1
    print(f"ater decremnt :{n}")

inc_dec(10)

a,b =10,20
if a == b:
    print("numbers are equal")
else:
    print("numbers are not equal")

def relational_operators(a, b):
    print("a < b:", a < b)
    print("a <= b:", a <= b)
    print("a > b:", a > b)
    print("a >= b:", a >= b)

relational_operators(10, 20)