from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 1

    def __post_init__(self):
        if self.price < 0:
            raise ValueError(f"цена не может быть отрицательной: {self.price}")
        if self.quantity < 0:
            raise ValueError(f"количество не может быть отрицательным: {self.quantity}")

    @property
    def total(self):
        return self.price * self.quantity
