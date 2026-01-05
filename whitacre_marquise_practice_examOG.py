class Product:
    def __init__(self, sku, name, price):
        self.sku = sku
        self.name = name
        self.price = price

    def display_info(self):
        return f"Product SKU: {self.sku}, Name: {self.name}, Price: ${self.price:.2f}"


class Laptop(Product):
    def __init__(self, sku, name, price, storage, touchscreen):
        super().__init__(sku, name, price)
        self.storage = storage
      
        self.touchscreen = 'Yes' if str(touchscreen).strip().lower() in ('y', 'yes', 'true', '1') else 'No'

    def display_info(self):
        base_info = super().display_info()
        return f"{base_info}, Storage: {self.storage}GB, Touchscreen: {self.touchscreen}"


def get_float(prompt):
    while True:
        val = input(prompt)
        try:
            return float(val)
        except ValueError:
            print("Please enter a valid number.")


def get_int(prompt):
    while True:
        val = input(prompt)
        try:
            return int(val)
        except ValueError:
            print("Please enter a valid integer.")


def get_yes_no(prompt):
    while True:
        val = input(prompt).strip().lower()
        if val in ('y', 'yes'):
            return 'Yes'
        if val in ('n', 'no'):
            return 'No'
        print("Please answer Yes or No (y/n).")


if __name__ == '__main__':
    sku = input("Enter SKU: ")
    name = input("Enter Product Name: ")
    price = get_float("Enter Price: $")
    storage = get_int("Enter Storage (GB): ")
    touchscreen = get_yes_no("Does it have a touchscreen? (y/n): ")

    laptop1 = Laptop(sku, name, price, storage, touchscreen)
    print(laptop1.display_info())

    disc = input("Enter discount percent (e.g. 15) or press Enter to skip: ").strip()
    if disc:
        try:
            d = float(disc)
            discounted_price = price * (1 - d / 100)
            print(f"Price after {d:.0f}% discount: ${discounted_price:.2f}")
        except ValueError:
            print("Invalid discount value; skipping discount.")

    try:
        with open('sales.txt', 'r') as f:
            for line in f:
                clean_line = line.strip()
                if clean_line:
                    print("Sale record:", clean_line)
    except FileNotFoundError:

        pass


    ##