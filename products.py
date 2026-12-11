"""Product class for the Best Buy store."""


class Product:
    """A product in the store with name, price, quantity and active state."""

    def __init__(self, name, price, quantity):
        """Create a product. Raise ValueError if an attribute is invalid."""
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
        """Raise ValueError if the quantity is negative."""
        if quantity < 0:
            raise ValueError("Product quantity must be greater or equal to zero")

    def get_quantity(self) -> int:
        """Return the quantity in stock."""
        return self.quantity

    def set_quantity(self, quantity):
        """Set the quantity in stock. Deactivate the product if it reaches 0."""
        self._validate_quantity(quantity)
        self.quantity = quantity

        if self.quantity == 0:
            self.deactivate()

    def is_active(self) -> bool:
        """Return True if the product is active."""
        return self.active

    def activate(self):
        """Activate the product."""
        self.active = True

    def deactivate(self):
        """Deactivate the product."""
        self.active = False

    def show(self):
        """Print the product to the console."""
        print(f"{self.name}, Price: {self.price}, Quantity: {self.quantity}")

    def buy(self, quantity) -> float:
        """Buy the given quantity, update the stock and return the total price.

        Raise ValueError if the product is inactive, the quantity is not
        positive or larger than the stock.
        """
        if not self.is_active():
            raise ValueError("Product is not active")
        if quantity <= 0:
            raise ValueError("Product quantity to buy must be greater than zero")
        if self.quantity < quantity:
            raise ValueError("Quantity larger than what exists")

        self.set_quantity(self.quantity - quantity)

        return quantity * self.price


def main():
    """Test the Product class."""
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
