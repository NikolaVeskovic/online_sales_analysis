from product import Product
from product_manager import ProductManager
from cart import Cart

# Kreiranje instance menadžera proizvoda
manager = ProductManager()

p1 = Product("Laptop", 85000, 5)
p2 = Product("Miš", 2500, 15)
p3 = Product("Tastatura", 4500, 10)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

# --- Kod sa grane add-cart-functionality ---
cart = Cart()
cart.add_to_cart(p1, 1)  # Kupujemo 1 laptop
cart.add_to_cart(p2, 2)  # Kupujemo 2 miša
cart.add_to_cart(p3, 1)  # Kupujemo 1 tastaturu

# Prikaz sadržaja korpe i ukupne vrednosti za naplatu
cart.display_cart()
print(f"\nUkupan iznos za naplatu: {cart.calculate_total()} RSD")