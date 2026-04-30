# ==============================
# Class with PRIVATE members
# ==============================

class A:
    def __init__(self):
        self.__x = 10   # Private variable (double underscore)

    def __private_method(self):
        print("Private method inside class A")

    def main(self):
        # Accessing private members inside same class
        print("Private variable:", self.__x)
        self.__private_method()


# ==============================
# Subclass trying to access PRIVATE
# ==============================

class B(A):
    def access_private(self):
        try:
            print(self.__x)   # ❌ Not accessible
        except:
            print("Cannot access private variable from subclass")

        try:
            self.__private_method()  # ❌ Not accessible
        except:
            print("Cannot access private method from subclass")


# ==============================
# Execution
# ==============================

objA = A()
objA.main()

objB = B()
objB.access_private()

#2
# ==============================
# Class with PROTECTED members
# ==============================

class A:
    def __init__(self):
        self._y = 20   # Protected variable

    def _protected_method(self):
        print("Protected method in class A")


# ==============================
# Same "package" class (Python file)
# ==============================

class SamePackage:
    def access(self):
        obj = A()
        print("Accessing protected variable:", obj._y)
        obj._protected_method()


# ==============================
# Child class (different package concept)
# ==============================

class B(A):
    def access(self):
        print("Access from child class:", self._y)
        self._protected_method()


# ==============================
# Different class (not recommended but possible in Python)
# ==============================

class Other:
    def access(self):
        obj = A()
        print("Access from different class:", obj._y)
        obj._protected_method()


# ==============================
# Execution
# ==============================

sp = SamePackage()
sp.access()

b = B()
b.access()

o = Other()
o.access()

#3
# ==============================
# Class with PUBLIC members
# ==============================

class A:
    def __init__(self):
        self.z = 30   # Public variable

    def public_method(self):
        print("Public method in class A")


# ==============================
# Access from same class
# ==============================

obj1 = A()
print("Same class access:", obj1.z)
obj1.public_method()


# ==============================
# Access from another class
# ==============================

class B:
    def access(self):
        obj = A()
        print("Different class access:", obj.z)
        obj.public_method()


b = B()
b.access()