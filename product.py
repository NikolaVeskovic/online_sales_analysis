class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        print(f"Proizvod: {self.name} | Cena: {self.price} RSD | Količina: {self.quantity}")

    def update_quantity(self, amount):
        self.quantity += amount
        print(f"Ažurirana količina za {self.name}. Nova količina: {self.quantity}")