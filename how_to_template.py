from abc import ABC, abstractmethod

 
# raise NotImplementedError("Vi kastar fel som anses som att programmet kan inte fortsätta om det inte hanteras korrekt!")

class Animal(ABC):
    @abstractmethod
    def move(self):
        raise NotImplementedError


class Dog(Animal):
    def __init__(self, age):
        if type(age) != int: raise TypeError("Herregud, age måste var INT!")
        self.age = age
        super().__init__()

    def bark(self):
        print("Voff!")

    def move(self):...


d = Dog("Fido")
# d.move()

class Hittepå:
    def __init__(self, text):
        self.text = text

    def method1(self):
        raise NotImplementedError
    

#print(hejsan)

# try:
#     h = Hittepå("Texten")
#     h.method1()
# except NotImplementedError as  e:
#     print(f"We must fix {e}")