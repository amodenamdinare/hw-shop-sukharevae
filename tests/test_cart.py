import pytest

from shop.cart import Cart
from shop.products import Product

def test_cart_starts_empty():
    """у новой корзины len == 0 и bool() — False"""
    cart = Cart()
    assert len(cart) == 0
    assert bool(cart) is False

def test_cart_iadd_and_len():
    """после += двух товаров len == 2: это позиции, не единицы товара (второй товар возьмите с quantity > 1)"""
    cart = Cart()
    cart += Product("чай", 149.5, 1)
    cart += Product("сыр", 320.0, 2)
    assert len(cart) == 2

def test_cart_getitem(cart):
    """cart[0] — первый добавленный товар; проверьте по имени"""
    assert cart[0].name == "чай"

def test_cart_contains(cart):
    """"чай" in cart — True, "хлеб" — False: поиск по имени, а не по объекту"""
    assert ("чай" in cart) is True
    assert ("хлеб" in cart) is False

def test_cart_bool_after_add():
    """после первого += корзина становится True"""
    cart = Cart()
    cart += Product("чай", 149.5, 1)
    assert bool(cart) is True

def test_cart_iter_order():
    """for обходит в порядке добавления: [p.name for p in cart]"""
    cart = Cart()
    cart += Product("чай", 149.5, 1)
    cart += Product("сыр", 320.0, 2)
    assert [p.name for p in cart] == ["чай", "сыр"]

def test_cart_total(cart):
    """на fixture cart сумма 859.75"""
    assert cart.total == 859.75

class TestCartContains:
    """три метода про in: товар есть / товара нет / точное совпадение имени ("Чай" — не то же самое, что "чай"""
    def test_cart_contains(self, cart):
        assert "чай" in cart

    def test_cart_not_contains(self, cart):
        assert "хлеб" not in cart

    def test_cart_not_contains_upper(self, cart):
        assert "Чай" not in cart
