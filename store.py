"""Store class that manages a list of products."""

import products
from products import Product


class Store:
    """A store holding a list of products."""

    def __init__(self, product_list):
        """Create a store with the given list of products."""
        self.products = product_list

    def add_product(self, product):
        """Add a product to the store."""
        self.products.append(product)

    def remove_product(self, product):
        """Remove a product from the store."""
        self.products.remove(product)

    def get_total_quantity(self) -> int:
        """Return the total quantity of all products, including inactive ones."""
        return sum(product.get_quantity() for product in self.products)

    def get_all_products(self) -> list[Product]:
        """Return all active products."""
        return [product for product in self.products if product.is_active()]

    @staticmethod
    def order(shopping_list) -> float:
        """Buy all (product, quantity) tuples and return the total price."""
        total_price = 0
        for product, quantity in shopping_list:
            total_price += product.buy(quantity)
        return total_price


def main():
    """Test the Store class."""
    product_list = [products.Product("MacBook Air M2", price=1450, quantity=100),
                    products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
                    products.Product("Google Pixel 7", price=500, quantity=250),
                    ]

    best_buy = Store(product_list)
    all_products = best_buy.get_all_products()
    print(best_buy.get_total_quantity())
    print(best_buy.order([(all_products[0], 1), (all_products[1], 2)]))


if __name__ == "__main__":
    main()
