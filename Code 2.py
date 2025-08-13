class Product:
    def __init__(self, name, quantity):
        self.name = str(name)
        self.quantity = int(quantity)

class Store:
    def __init__(self):
        self.__products = []

    def add_product(self, name, quantity):
        p = Product(name, quantity)
        self.__products.append(p)

    def show_products(self):
        print("Product List:")
        if not self.__products:
            print(" ")
            return
        for idx, p in enumerate(self.__products, start=1):
            print(f"{idx}. {p.name} - {p.quantity} units")

# my_store = Store()
# my_store.add_product("Laptop", 15)
# my_store.add_product("Mouse", 50)
# my_store.show_products()

