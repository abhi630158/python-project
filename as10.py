# Q1: Create a program to create two classes
# Q1.1: Create a constructor and a method for each class

class ClassOne:
    def __init__(self, name):   # Constructor
        self.name = name
        print("ClassOne Constructor Called")

    def display(self):          # Method
        print("Hello from ClassOne, Name:", self.name)


class ClassTwo:
    def __init__(self, age):    # Constructor
        self.age = age
        print("ClassTwo Constructor Called")

    def show(self):             # Method
        print("Hello from ClassTwo, Age:", self.age)


# Q1.2: __init__.py (Concept)
# from .class1 import ClassOne
# from .class2 import ClassTwo

# Q1.3: Import packages (Concept)
# from my_package import ClassOne, ClassTwo


# 
def main():
    obj1 = ClassOne("Abhishek")   # Object for ClassOne
    obj2 = ClassTwo(21)           # Object for ClassTwo

    obj1.display()                # Calling method
    obj2.show()                   # Calling method


# Run the program
if __name__ == "__main__":
    main()