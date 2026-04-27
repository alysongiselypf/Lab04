import unittest
from decimal import Decimal
from src.domain.product import Product

class TestProduct(unittest.TestCase):

    def setUp(self):
        self.product = Product("P1", "Laptop", Decimal("1000"))

    def test_apply_discount_valid(self):
        # Arrange
        expected_price = Decimal("900")

        # Act: Ejecutar el método bajo prueba
        new_price = self.product.apply_discount(10)

        # Assert: Verificar el resultado
        self.assertEqual(new_price, expected_price, 
                         "El precio con descuento debe ser correcto.")

    def test_apply_discount_invalid(self):
        # Arrange & Act & Assert: Verificar que se lanza excepción
        with self.assertRaises(ValueError):
            self.product.apply_discount(0)

if __name__ == "__main__":
    unittest.main()
