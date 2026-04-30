class Demo:

    # Method with default arguments
    def add(self, a=None, b=None, c=None):
        
        # Case 1: Only one parameter
        if a is not None and b is None and c is None:
            print("One parameter method called")
            print("Value:", a)
        
        # Case 2: Two parameters
        elif a is not None and b is not None and c is None:
            print("Two parameters method called")
            print("Sum:", a + b)
        
        # Case 3: Three parameters
        elif a is not None and b is not None and c is not None:
            print("Three parameters method called")
            print("Sum:", a + b + c)
        
        else:
            print("No valid input")


# MAIN PROGRAM
obj = Demo()

# Calling method with different number of parameters
obj.add(10)          # One parameter
obj.add(10, 20)      # Two parameters
obj.add(10, 20, 30)  # Three parameters

#2
class Demo:

    def show(self, *args):

        # One parameter (int)
        if len(args) == 1 and isinstance(args[0], int):
            print("One parameter (int)")
            print(args[0])

        # Two parameters (int, string)
        elif len(args) == 2 and isinstance(args[0], int) and isinstance(args[1], str):
            print("Two parameters (int, string)")
            print(args[0], args[1])

        # Two parameters (string, float)
        elif len(args) == 2 and isinstance(args[0], str) and isinstance(args[1], float):
            print("Two parameters (string, float)")
            print(args[0], args[1])

        else:
            print("Invalid input")


# MAIN
obj = Demo()

obj.show(5)
obj.show(5, "Python")
obj.show("Code", 2.5)

#3
class Demo:
    def show(self, a=None):
        if a is None:
            print("No argument")
        else:
            print("Argument:", a)

obj = Demo()
obj.show()
obj.show(10)