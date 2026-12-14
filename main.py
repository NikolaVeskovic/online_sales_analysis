from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

# Zadržavamo nova imena proizvoda sa master grane
p1 = Product("Premium Laptop", 95000, 3)
p2 = Product("Gaming Miš", 3500, 20)
p3 = Product("Mehanička Tastatura", 5500, 8)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

# Dodajemo funkcionalnost korpe sa add-cart-functionality grane
cart = Cart()
cart.add_to_cart(p1, 1)
cart.add_to_cart(p2, 2)
cart.add_to_cart(p3, 1)

cart.display_cart()
print(f"\nUkupan iznos za naplatu: {cart.calculate_total()} RSD")