from shop.cart import Cart
from shop.coupons import PercentageCoupon


class Receipt:
    def __init__(self, cart: Cart, coupon: PercentageCoupon = None):
        self.cart = cart
        self.coupon = coupon

    def __str__(self):
        lines = []
        lines.append(f"{'Товар':<12}{'Кол-во':>6}{'Сумма':>12}")
        for line in self.cart:
            lines.append(f"{line.name:<12}{line.quantity:>6}{line.total:>12.2f}")
        lines.append("─" * 30)
        lines.append(f"{'Итого:':<18}{self.cart.total:>12.2f}")

        if self.coupon is not None:
            payment = self.coupon(self.cart)
            discount = round(self.cart.total - payment, 2)
            lines.append(f"{f'Скидка {self.coupon.percent}%:':<18}{-discount:>12.2f}")
            lines.append(f"{'К оплате:':<18}{payment:>12.2f}")

        return "\n".join(lines)

    def __len__(self):
        return len(self.cart)
