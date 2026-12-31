import pytest

from shop.cart import Cart
from shop.coupons import FixedCoupon, PercentageCoupon
from shop.products import Product


def test_percent_discount(cart):
    """PercentageCoupon(10)(cart) == 773.77, округление до 2 знаков"""
    assert PercentageCoupon(10)(cart) == 773.77


def test_percent_zero_ok(cart):
    """PercentageCoupon(0) валиден и не меняет сумму — граничное значение 0 разрешено"""
    assert PercentageCoupon(0)(cart) == cart.total


@pytest.mark.parametrize(
    "percent",
    [-5, 101, 150],
    ids=["negative-value", "out-of-limit", "out-of-limit-too"],
)
def test_percent_out_of_range(percent):
    """parametrize: −5, 101, 150 → ValueError (с ids=))"""
    with pytest.raises(ValueError, match="процент"):
        PercentageCoupon(percent)


def test_percent_eq(cart):
    """купоны с равным процентом равны, с разным — нет; купон ≠ корзина"""
    assert PercentageCoupon(10) == PercentageCoupon(10)
    assert PercentageCoupon(10) != PercentageCoupon(20)
    assert PercentageCoupon(10) != cart


def test_percent_repr():
    """repr == "PercentageCoupon(10%)"""
    assert repr(PercentageCoupon(10)) == "PercentageCoupon(10%)"


def test_fixed_discount(cart):
    """FixedCoupon(50)(cart) == 809.75)"""
    assert FixedCoupon(50)(cart) == 809.75


def test_fixed_floor(cart):
    """скидка больше суммы: FixedCoupon(10_000)(cart) == 0.0 — граничный случай"""
    assert FixedCoupon(10_000)(cart) == 0.0


def test_fixed_validation():
    """отрицательная сумма → ValueError; repr == "FixedCoupon(50₽)"""
    with pytest.raises(ValueError, match="значение"):
        FixedCoupon(-10)
    assert repr(FixedCoupon(50)) == "FixedCoupon(50₽)"


def test_fixed_discount_larger_than_small_total():
    cart = Cart()
    cart += Product("спички", 5.0, 1)
    assert FixedCoupon(100)(cart) == 0.0


def test_percent_99_small_total():
    cart = Cart()
    cart += Product("спички", 5.0, 1)
    assert PercentageCoupon(99)(cart) == 0.05
