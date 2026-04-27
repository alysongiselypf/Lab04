from typing import Dict
from src.domain.product import Product

class ProductRepository:
    def __init__(self):
        # Usamos un diccionario para simular almacenamiento en memoria
        self._storage: Dict[str, Product] = {}

    def add(self, product: Product):
        self._storage[product.id] = product

    def find_by_id(self, product_id: str):
        return self._storage.get(product_id)

    def remove(self, product_id: str):
        if product_id in self._storage:
            del self._storage[product_id]

