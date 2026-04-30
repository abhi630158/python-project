# ==========================================================
# 7. INHERITANCE + RUNTIME POLYMORPHISM (METHODS + VARIABLES)
# ==========================================================

# -------------------------
# Super Class A
# -------------------------
class A:
    def __init__(self):
        self.name = "Class A Variable"

    # Specific method 1
    def methodA1(self):
        print("This is methodA1 from Class A")

    # Specific method 2
    def methodA2(self):
        print("This is methodA2 from Class A")

    # Overridden method
    def commonMethod(self):
        print("Common Method from Class A")

    # Method to show variable
    def showVariable(self):
        print("Variable from A:", self.name)


# -------------------------
# Sub Class B (inherits A)
# -------------------------
class B(A):
    def __init__(self):
        super().__init__()
        self.name = "Class B Variable"

    # Specific method 1
    def methodB1(self):
        print("This is methodB1 from Class B")

    # Specific method 2
    def methodB2(self):
        print("This is methodB2 from Class B")

    # Overridden method
    def commonMethod(self):
        print("Common Method from Class B")

    def showVariable(self):
        print("Variable from B:", self.name)


# -------------------------
# Sub Class C (inherits B)
# -------------------------
class C(B):
    def __init__(self):
        super().__init__()
        self.name = "Class C Variable"

    # Specific method 1
    def methodC1(self):
        print("This is methodC1 from Class C")

    # Specific method 2
    def methodC2(self):
        print("This is methodC2 from Class C")

    # Overridden method
    def commonMethod(self):
        print("Common Method from Class C")

    def showVariable(self):
        print("Variable from C:", self.name)


# ==========================================================
# MAIN CLASS
# ==========================================================
if __name__ == "__main__":

    print("----- Creating Objects -----")
    objA = A()
    objB = B()
    objC = C()

    # ======================================================
    # Calling methods using their own objects
    # ======================================================
    print("\n----- Methods of Class A -----")
    objA.methodA1()
    objA.methodA2()
    objA.commonMethod()

    print("\n----- Methods of Class B -----")
    objB.methodB1()
    objB.methodB2()
    objB.commonMethod()

    print("\n----- Methods of Class C -----")
    objC.methodC1()
    objC.methodC2()
    objC.commonMethod()

    # ======================================================
    # Runtime Polymorphism (Superclass reference)
    # ======================================================
    print("\n----- Runtime Polymorphism (Methods) -----")

    ref = objB   # A type reference (Python is dynamic)
    ref.commonMethod()   # Calls B's method

    ref = objC
    ref.commonMethod()   # Calls C's method

    # ======================================================
    # Data Members / Instance Variables
    # ======================================================
    print("\n----- Data Members (Variables) -----")

    objA.showVariable()
    objB.showVariable()
    objC.showVariable()

    # Runtime polymorphism with variables
    print("\n----- Runtime Polymorphism (Variables) -----")

    ref = objB
    ref.showVariable()   # B variable

    ref = objC
    ref.showVariable()   # C variable