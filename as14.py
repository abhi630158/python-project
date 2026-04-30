#1
a = 10
b = 0
print(a / b)

#2
try:
    a = 10
    b = 0
    print(a / b)
except ZeroDivisionError:
    print("Arithmetic Exception occurred")

#3
def divide():
    a = 10
    b = 0
    print(a / b)

divide()

#4
try:
    num = int("abc")
    print(10 / 0)
except ValueError:
    print("Value Error occurred")
except ZeroDivisionError:
    print("Arithmetic Error occurred")

#5
age = 0

if age < 0:
    raise Exception("Age cannot be negative")

#6

class MyException(Exception):
    pass

try:
    raise MyException("This is my custom exception")
except MyException as e:
    print(e)

#7
try:
    print(10 / 2)
except ZeroDivisionError:
    print("Error")
finally:
    print("Finally block always executes")

#8
print(5 / 0)

#9
f = open("unknown.txt", "r")

#10
import unknownmodule

#11
with open("/invalid/path/file.txt", "r") as f:
    data = f.read()

#12
class Test:
    x = 10

obj = Test()
print(obj.y)