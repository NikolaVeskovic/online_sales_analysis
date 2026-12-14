from product import Product
from product_manager import ProductManager

manager = ProductManager()

# Promenjena imena i količine proizvoda na glavnoj grani
p1 = Product("Premium Laptop", 95000, 3)
p2 = Product("Gaming Miš", 3500, 20)
p3 = Product("Mehanička Tastatura", 5500, 8)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

# Linije koda koje se odnose na prikaz zaliha i ukupne vrednosti inventara su obrisane!