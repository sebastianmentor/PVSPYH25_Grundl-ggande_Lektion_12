class X:
    def visa(self):
        print("X")
        super().visa()

class Y:
    def visa(self):
        print("Y")
        super().visa()

class Z(X, Y):
    def __init__(self):
        print("Vi är i Z!")
    def visa(self):
        print("Z")
        super().visa()

class Slut:
    def __init__(self):
        print("Vi är i Slut!")
    def visa(self):
        print("Slut")

class Alla(Z, Slut):
    pass

obj = Alla()
obj.visa()
