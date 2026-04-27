import unittest
from src.domain.product import Product
from src.infrastructure.product_repository import ProductRepository
from decimal import Decimal

class TestProductRepository(unittest.TestCase):

    def setUp(self):
        # Arrange: Inicializar el repositorio
        self.repo = ProductRepository()
        self.product = Product("P1", "Laptop", Decimal("1000"))
        self.repo.add(self.product)

    def test_find_existing_product(self):
        # Act
        result = self.repo.find_by_id("P1")
        # Assert
        self.assertIsNotNone(result)
        self.assertEqual(result.name, "Laptop")

    def test_find_non_existing_product(self):
        result = self.repo.find_by_id("P99")
        self.assertIsNone(result)

    def test_remove_existing_product(self):
        self.repo.remove("P1")
        self.assertIsNone(self.repo.find_by_id("P1"))

    def test_remove_non_existing_product(self):
        # No debe lanzar error al intentar eliminar inexistente
        self.repo.remove("P99")
        self.assertIsNone(self.repo.find_by_id("P99"))

if __name__ == "__main__":
    unittest.main()
