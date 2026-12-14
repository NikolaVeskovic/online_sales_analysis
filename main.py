from product import Product
from product_manager import ProductManager

# Kreiranje instance menadžera proizvoda
manager = ProductManager()

# Dodavanje proizvoljnih proizvoda
p1 = Product("Laptop", 85000, 5)
p2 = Product("Miš", 2500, 15)
p3 = Product("Tastatura", 4500, 10)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

# Prikaz proizvoda i ukupne vrednosti inventara
manager.display_all_products()
print(f"\nUkupna vrednost inventara: {manager.get_total_value()} RSD")