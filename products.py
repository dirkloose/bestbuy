class Product:

    def __init__(self, name, price, quantity):
        if not name:
            raise ValueError("Product name cannot be empty")
        if price < 0:
            raise ValueError("Product price must be greater or equal to zero")
        self._validate_quantity(quantity)

        self.price = price
        self.name = name
        self.quantity = quantity
        self.active = True

    @staticmethod
    def _validate_quantity(quantity):
        if quantity < 0:
            raise ValueError("Product quantity must be greater or equal to zero")

    def get_quantity(self) -> int:
        return self.quantity

    def set_quantity(self, quantity):
        self._validate_quantity(quantity)
        self.quantity = quantity

        if self.quantity == 0:
            self.deactivate()

    def is_active(self) -> bool:
        return self.active

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def show(self):
        print(f"{self.name}, Price: {self.price}, Quantity: {self.quantity}")

    def buy(self, quantity) -> float:
        if not self.is_active():
            raise ValueError("Product is not active")
        if quantity <= 0:
            raise ValueError("Product quantity to buy must be greater than zero")
        if self.quantity < quantity:
            raise ValueError("Quantity larger than what exists")

        self.set_quantity(self.quantity - quantity)

        return quantity * self.price


def main():
    bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
    mac = Product("MacBook Air M2", price=1450, quantity=100)

    print(bose.buy(50))
    print(mac.buy(100))
    print(mac.is_active())

    bose.show()
    mac.show()

    bose.set_quantity(1000)
    bose.show()


if __name__ == "__main__":
    main()
