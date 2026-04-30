class Student:
    def _init_(self,name=None,age=None):
     if name is None and age is None:
        print("Default concstructor called")
     elif age is None :
        self.name = name
        print("one Argument Constructor called")
        print("Name:",self.name)
     else:
        self.name = name 
        self.age = age
        print(" two argument constructor called")
        print("Name:",self.name,"Age:",self.age)

print("Creating object1")
obj1 =Student()
obj1._init_()
obj1._init_("Abhishek")
obj1._init_("Abhishek",22)

#2
class parent:
    def __init__(self, name=None):
        if name is None:
            print("Parent default constructor called")
        else:
            print("Parent parameterized constructor called")
            print("Name:", name)

class child(parent):
    def __init__(self):
        print("Child constructor (default)")
        super().__init__()

class child2(parent):
    def __init__(self, name=None):
        print("Child constructor (parameterized)")
        super().__init__(name)

obj1 = child2()         # calls child2.__init__ with name=None
obj2 = child2("Alice")  # calls child2.__init__ with name="Alice"
obj3 = child()          # calls child.__init__


# 3 question

class PublicClass:
    def __init__(self, name):
        self.name = name
        print(f"Public: name = {self.name}")


class ProtectedClass:
    def __init__(self, name):
        self._name = name
        print(f"Protected: _name = {self._name}")


class PrivateClass:
    __instance = None

    def __init__(self, name):
        self.__name = name
        print(f"Private: __name = {self.__name}")  # Fixed: was self._name

    @classmethod
    def create(cls, name):              # Singleton factory method
        if cls.__instance is None:
            cls.__instance = cls(name)
        return cls.__instance


class DefaultClass:
    def __init__(self):
        self.name = "Default"
        print(f"Default: name = {self.name}")


# ======= Main =======
if __name__ == "__main__":

    print("--- 1. Public ---")
    obj = PublicClass("Alice")
    print(f"Accessed: {obj.name}")

    print("\n--- 2. Protected ---")
    obj = ProtectedClass("Bob")
    print(f"Accessed: {obj._name}")

    print("\n--- 3. Private (Singleton) ---")
    obj = PrivateClass.create("David")
    print(f"Accessed via mangling: {obj._PrivateClass__name}")  # Fixed name mangling

    print("\n--- 4. Default ---")
    obj = DefaultClass()
    print(f"Accessed: {obj.name}")


# 4 question

class Employee:
    
    # Constructor
    def __init__(self, name, salary, role):  # Fixed: was _init_
        # Attributes (variables inside object)
        self.name = name
        self.salary = salary
        self.role = role

    # Method to display details
    def display(self):
        print("Employee Name:", self.name)
        print("Employee Salary:", self.salary)
        print("Employee Role:", self.role)


# MAIN PROGRAM

# Creating objects
emp1 = Employee("Abhishek", 50000, "Developer")
emp2 = Employee("Ravi", 40000, "Tester")

# Calling method
emp1.display()
print("-----")
emp2.display()