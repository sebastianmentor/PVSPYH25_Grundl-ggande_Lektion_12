class Product:
    def __init__(self, namn):
        self.namn = namn


class Electronics(Product):
    def __init__(self, namn, CE):
        super().__init__(namn)
        self._is_ceritfied = CE