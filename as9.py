from abc import ABC, abstractmethod

# 1. Abstract class with abstract and non-abstract methods
class Animal(ABC):

    @abstractmethod
    def make_sound(self):
        pass

    def eat(self):
        print("Animal is eating")


# 2, 3, 4. Subclass implementation and method calls
class Dog(Animal):

    def make_sound(self):
        print("Dog barks")

    def main():
        # 2. Object of child class using abstract class reference
        a = Dog()
        a.eat()   # calling non-abstract method

        # 3. Instance of child class and call abstract method
        d1 = Dog()
        d1.make_sound()

        # 4. Instance of child class and call non-abstract method
        d2 = Dog()
        d2.eat()


# Run main
Dog.main()