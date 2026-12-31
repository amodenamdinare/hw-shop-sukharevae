class PercentageCoupon:
    def __init__(self, percent: float):
        self.percent = percent
        if self.percent < 0 or self.percent > 100:
            raise ValueError(
                f"Ожидаем процент от 0 до 100, текущее значение {self.percent}"
            )

    def __call__(self, cart):
        return round(cart.total * (1 - self.percent / 100), 2)

    def __eq__(self, other):
        if not isinstance(other, PercentageCoupon):
            return NotImplemented
        return (self.percent) == (other.percent)

    def __repr__(self):
        return f"PercentageCoupon({self.percent}%)"


class FixedCoupon:
    def __init__(self, amount: float):
        self.amount = amount
        if self.amount < 0:
            raise ValueError(f"Отрицательное значение купона {self.amount}")

    def __call__(self, cart) -> float:
        return round(max(0, cart.total - self.amount), 2)

    def __eq__(self, other):
        if not isinstance(other, FixedCoupon):
            return NotImplemented
        return self.amount == other.amount

    def __repr__(self):
        return f"FixedCoupon({self.amount}₽)"
