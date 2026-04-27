import unittest
from unittest.mock import MagicMock
from decimal import Decimal
from src.domain.product import Product
from src.application.product_service import ProductService

class TestProductService(unittest.TestCase):
    def setUp(self):
        self.mock_repo = MagicMock()
        self.service = ProductService(self.mock_repo)
        self.product = Product("P01", "Laptop", Decimal("1000"))

    def test_add_product_calls_repository(self):
        self.service.add_product(self.product)
        self.mock_repo.add.assert_called_once_with(self.product)

    def test_find_existing_product(self):
        self.mock_repo.find_by_id.return_value = self.product
        result = self.service.find_product("P01")
        self.assertEqual(result, self.product)

    def test_find_non_existing_product(self):
        self.mock_repo.find_by_id.return_value = None
        result = self.service.find_product("P99")
        self.assertIsNone(result)

    def test_apply_valid_discount(self):
        new_price = self.service.apply_discount(self.product, 10)
        self.assertEqual(new_price, Decimal("900"))

    def test_apply_invalid_discount(self):
        with self.assertRaises(ValueError):
            self.service.apply_discount(self.product, 0)
        with self.assertRaises(ValueError):
            self.service.apply_discount(self.product, 100)

if __name__ == "__main__":
    unittest.main()
