from decimal import Decimal
from src.domain.product import Product

class ProductService:
    def __init__(self, repository):
        self.repository = repository

    def add_product(self, product: Product):
        self.repository.add(product)

    def find_product(self, product_id: str):
        return self.repository.find_by_id(product_id)

    def apply_discount(self, product: Product, percent: int):
        return product.apply_discount(percent)
