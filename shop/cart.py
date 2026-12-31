class Cart:

    def __init__(self):
        self._products = []

    def __iadd__(self, product):
        self._products.append(product)
        return self

    def __len__(self):
        return len(self._products)

    def __getitem__(self, pos):
        return self._products[pos]

    def __contains__(self, name):
        return name.lower() in (p.name.lower() for p in self._products)

    def __bool__(self) -> bool:
        return len(self._products) > 0

    def __iter__(self):
        for p in self._products:
            yield p

    @property
    #total → сумма всех product.total
    def total(self):
        return sum(p.total for p in self._products)