class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def display_all_products(self):
        print("\n--- Dostupni Proizvodi ---")
        for prod in self.products:
            prod.display_info()

    def get_total_value(self):
        total = sum(prod.price * prod.quantity for prod in self.products)
        return total