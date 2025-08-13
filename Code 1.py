product_list = []

def add_product(product_list):
    name = input("Product name: ").strip()
    while True:
        qty_raw = input("Product quantity: ").strip()
        try:
            quantity = int(qty_raw)
            break
        except ValueError:
            print("Try again")
    product = {"name": name, "quantity": quantity}
    product_list.append(product)

def show_products(product_list):
    print("Product List:")
    if not product_list:
        print("")
        return
    for i, item in enumerate(product_list, start=1):
        print(f"{i}. {item['name']} - {item['quantity']} units")