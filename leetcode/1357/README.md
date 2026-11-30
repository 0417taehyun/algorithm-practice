# 1357. Apply Discount Every n Orders

## Problem

- [1357. Apply Discount Every n Orders](https://leetcode.com/problems/apply-discount-every-n-orders)

## Solution

### 1. Simulation

```Python
class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.count = 0
        self.products = {}
        for product, price in zip(products, prices):
            self.products[product] = {
                "price": float(price),
                "sale": price*((100-discount)/100)
            }

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        total = 0.0
        for product_id, count in zip(product, amount):
            if self.count % self.n == 0:
                total += self.products[product_id]["sale"] * count
            else:
                total += self.products[product_id]["price"] * count

        return total


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
```

- Time complexity is O(N).
- Space complexity is O(N).
