class A:
    def __init__(self):
        print("Init A")

    def method1(self):
        print("Method1 A")

class B:
    def __init__(self):
        print("Init B")

    def method1(self):
        print("Method1 B")
        print(self.value)

class C(A, B):
    def __init__(self):
        print("Init C")
        self.value = "C"
        A.__init__(self)  # Måste kalla manuellt
        B.__init__(self)  # Måste kalla manuellt

    def method1(self):
        B.method1(self)

obj = C()
obj.method1()
