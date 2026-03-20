import unittest
from modelos import ClienteRegular, ClientePremium
from excepciones import ValidacionError

class TestGIC(unittest.TestCase):
    
    def test_telefono_valido(self):
        """Prueba que un teléfono de 9 dígitos sea aceptado."""
        cliente = ClienteRegular("1", "Oscar", "oscar@mail.com", "987654321")
        self.assertEqual(cliente.telefono, "987654321")

    def test_telefono_invalido_letras(self):
        """Prueba que falle si el teléfono tiene letras."""
        with self.assertRaises(ValidacionError):
            ClienteRegular("2", "Test", "test@mail.com", "98765432A")

    def test_telefono_corto(self):
        """Prueba que falle si tiene menos de 9 dígitos."""
        with self.assertRaises(ValidacionError):
            ClienteRegular("3", "Test", "test@mail.com", "12345")

    def test_polimorfismo_premium(self):
        """Verifica que el descuento se aplique correctamente en el detalle."""
        cp = ClientePremium("4", "Danae", "danae@mail.com", "999888777", 15)
        self.assertIn("15%", cp.mostrar_detalle())

if __name__ == "__main__":
    unittest.main()