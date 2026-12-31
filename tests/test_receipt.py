import pytest

from shop.receipt import Receipt
from shop.coupons import PercentageCoupon

def test_receipt_len(cart):
    """len(Receipt(cart, ...)) == числу позиций (3)"""
    assert len(Receipt(cart)) == 3

def test_receipt_full(cart):
    """с купоном в str(receipt) есть строки «Итого», «Скидка», «К оплате» и имя каждого товара"""
    receipt = Receipt(cart, PercentageCoupon(10))
    assert "Итого" in str(receipt)
    assert "Скидка" in str(receipt)
    assert "К оплате" in str(receipt)
    assert "чай" in str(receipt)
    assert "сыр" in str(receipt)
    assert "кофе" in str(receipt)

def test_receipt_no_coupon(cart):
    """без купона «Итого» есть, а «К оплате» — нет"""
    receipt = Receipt(cart)
    assert "Итого" in str(receipt)
    assert "К оплате" not in str(receipt)

def test_receipt_amounts(cart):
    """в чеке числа 859.75 (итого) и 773.77 (к оплате)"""
    receipt = Receipt(cart, PercentageCoupon(10))
    assert "859.75" in str(receipt)
    assert "773.77" in str(receipt)