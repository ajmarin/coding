class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.count = 0
        self.n = n
        self.discount = (100 - discount) / 100
        self.price_dict = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        subtotal = sum(self.price_dict[p] * qtty for p, qtty in zip(product, amount))
        self.count += 1
        return subtotal * (self.discount if self.count % self.n == 0 else 1)
