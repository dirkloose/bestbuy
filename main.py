"""Command line user interface for the Best Buy store."""

import products
import store


def start(best_buy):
    """Show the menu and run the chosen action until the user quits."""
    while True:
        print_menu()
        cmd = input("Please choose a number: ")
        match cmd:
            case "1":
                list_all_products(best_buy)
            case "2":
                show_total_amount(best_buy)
            case "3":
                make_order(best_buy)
            case "4":
                break
            case _:
                print("Error with your choice! Try again!")


def print_menu():
    """Print the store menu."""
    print("")
    print("   Store Menu")
    print("   ----------")
    print("1. List all products in store")
    print("2. Show total amount in store")
    print("3. Make an order")
    print("4. Quit")


def list_all_products(best_buy):
    """Print all active products with their number."""
    print("------")
    for index, product in enumerate(best_buy.get_all_products(), start=1):
        print(f"{index}. {product.name}, Price: ${product.price}, Quantity: {product.quantity}")
    print("------")


def show_total_amount(best_buy):
    """Print the total quantity of all items in the store."""
    total_amount = best_buy.get_total_quantity()
    print(f"Total of {total_amount} items in store")


def make_order(best_buy):
    """Collect products and amounts from the user and place the order."""
    # list all products
    list_all_products(best_buy)

    # show how to use text
    print("When you want to finish order, enter empty text.")

    # collect the order items first, order them all at the end
    shopping_list = []

    # receive input to buy in a loop
    while True:
        product_to_buy = input("Which product # do you want? ")
        amount_to_buy = input("What amount do you want? ")

        # empty input -> finish order
        if not product_to_buy or not amount_to_buy:
            break

        try:
            # inputs must be numbers
            if not product_to_buy.isdigit() or not amount_to_buy.isdigit():
                raise ValueError

            product_to_buy = int(product_to_buy)
            amount_to_buy = int(amount_to_buy)

            # product number must exist
            all_products = best_buy.get_all_products()
            if product_to_buy < 1 or product_to_buy > len(all_products):
                raise ValueError

            # amount and stock are checked later by Product.buy()
            # amount 0 is accepted like in the demo, but not ordered
            product = all_products[product_to_buy - 1]
            if amount_to_buy > 0:
                shopping_list.append((product, amount_to_buy))
            print("Product added to list!")
        except ValueError:
            print("Error adding product!")
        print()

    # place the whole order at once
    if shopping_list:
        try:
            total_price = best_buy.order(shopping_list)
            print("********")
            print(f"Order made! Total payment: ${total_price}")
        except ValueError as error:
            print(f"Error while making order! {error}")


def main():
    """Set up the initial inventory and start the store."""
    # setup initial stock of inventory
    product_list = [products.Product("MacBook Air M2", price=1450, quantity=100),
                    products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
                    products.Product("Google Pixel 7", price=500, quantity=250)
                    ]
    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()
