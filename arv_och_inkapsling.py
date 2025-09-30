class A:
    def __init__(self):
        self._hemlighet = "Hemlighet hos A"
        self.__hemlighet = "Superhemlighet hos A"

    def print_superhemlighet(self):
        print(type(self))
        print(self.__hemlighet)


class B(A):
    def __init__(self):
        super().__init__()

    def print_hemlighet(self):
        print(self._hemlighet)

    # def print_superhemlighet(self):
    #     print(self.__hemlighet)


b = B()
b.print_hemlighet()
b.print_superhemlighet()