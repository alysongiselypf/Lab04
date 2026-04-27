from decimal import Decimal

class Product:
    def __init__(self, id: str, name: str, price: Decimal):
        if not id or id.strip() == "":
            raise ValueError("Product id cannot be empty.")
        if not name or name.strip() == "":
            raise ValueError("Product name cannot be empty.")
        if price is None or price <= 0:
            raise ValueError("Product price must be positive.")

        self.id = id
        self.name = name
        self.price = price

    def apply_discount(self, percent: int):
        if percent <= 0 or percent >= 100:
            raise ValueError("Discount must be between 0 and 100.")
        discount_amount = (self.price * Decimal(percent)) / Decimal(100)
        self.price -= discount_amount
        return self.price

