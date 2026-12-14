class Cart:
    def __init__(self):
        self.cart_items = []

    def add_to_cart(self, product, quantity):
        if product.quantity >= quantity:
            self.cart_items.append({"product": product, "quantity": quantity})
            product.quantity -= quantity
            print(f"Dodato u korpu: {product.name} (Količina: {quantity})")
        else:
            print(f"Nema dovoljno proizvoda {product.name} na stanju!")

    def calculate_total(self):
        return sum(item["product"].price * item["quantity"] for item in self.cart_items)

    def display_cart(self):
        print("\n--- Sadržaj Korpe ---")
        for item in self.cart_items:
            prod = item["product"]
            print(f"{prod.name} x {item['quantity']} - {prod.price * item['quantity']} RSD")
            