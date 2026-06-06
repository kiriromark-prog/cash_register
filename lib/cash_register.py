#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        if isinstance(discount, float) and discount.is_integer():
            discount = int(discount)
        if not isinstance(discount, int) or discount < 0 or discount > 100:
            print("Not valid discount")
            discount = 0

        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    def add_item(self, title, price, quantity=1):
        self.total += price * quantity
        self.items.extend([title] * quantity)
        self.previous_transactions.append({
            "item": title,
            "price": price,
            "quantity": quantity,
        })

    def apply_discount(self):
        if self.discount == 0:
            print("There is no discount to apply.")
            return

        discounted_total = self.total * (100 - self.discount) / 100
        self.total = int(discounted_total) if discounted_total.is_integer() else discounted_total
        print(f"After the discount, the total comes to ${self.total}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last_transaction = self.previous_transactions.pop()
        title = last_transaction["item"]
        price = last_transaction["price"]
        quantity = last_transaction["quantity"]

        self.total -= price * quantity
        for _ in range(quantity):
            for index in range(len(self.items) - 1, -1, -1):
                if self.items[index] == title:
                    self.items.pop(index)
                    break

        if isinstance(self.total, float) and self.total.is_integer():
            self.total = int(self.total)
