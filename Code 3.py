import uuid

class OnlineShop:
    def __init__(self, name, url):
        self._name = str(name)
        self._url = str(url)
        self._products = []

    @property
    def name(self):
        return self._name

    @property
    def url(self):
        return self._url

    @property
    def products(self):
        return tuple(self._products)

    def register_product(self, product):
        if isinstance(product, ProductV2):
            self._products.append(product)
        else:
            raise TypeError("Product must be an instance of ProductV2")

    def add_items_to_cart(self, customer, product, quantity):
        if not isinstance(customer, Customer):
            raise TypeError("Customer must be an instance of Customer")
        if not isinstance(product, ProductV2):
            raise TypeError("Product must be an instance of ProductV2")
        q = int(quantity)
        if q <= 0:
            raise ValueError("Quantity must be greater than 0")

        for item in customer.cart:
            if item["product"] is product:
                item["quantity"] += q
                break
        else:
            customer.cart.append({"product": product, "quantity": q})

    def checkout(self, customer):
        if not isinstance(customer, Customer):
            raise TypeError("Customer must be an instance of Customer")
        if not customer.cart:
            print("Cart is empty. Cannot checkout.")
            return None
        items = []
        total = 0.0
        for entry in customer.cart:
            p = entry["product"]
            qty = int(entry["quantity"])
            subtotal = p.price * qty
            items.append({
                "name": p.name,
                "price": p.price,
                "quantity": qty,
                "subtotal": subtotal
            })
            total += subtotal
        order_id = str(uuid.uuid4())
        order = {
            "order_id": order_id,
            "items": items,
            "total": total
        }
        customer.past_orders.append(order)
        customer.cart.clear()
        print(f"Checkout successful! Order ID = {order_id}")
        print(f"Total amount: {total:.2f}")
        return order

    def order_tracking(self, customer, order_id):
        if not isinstance(customer, Customer):
            raise TypeError("Customer must be an instance of Customer")
        for order in customer.past_orders:
            if order["order_id"] == order_id:
                print("=== Order Details ===")
                print(f"Order ID: {order['order_id']}")
                for i, it in enumerate(order["items"], start=1):
                    print(f"{i}. {it['name']} x{it['quantity']} @ {it['price']:.2f} = {it['subtotal']:.2f}")
                print(f"Total: {order['total']:.2f}")
                return order
        print("Order not found.")
        return None
    
class ProductV2:
    def __init__(self, name, description, price, online_shop: OnlineShop):
        self._name = str(name)
        self._description = str(description)
        self._price = float(price)
        if not isinstance(online_shop, OnlineShop):
            raise TypeError("Online_shop must be an instance of OnlineShop")
        self._online_shop = online_shop

    @property
    def name(self):
        return self._name
    
    @property
    def description(self):
        return self._description

    @property
    def price(self):
        return self._price

    @property
    def online_shop(self):
        return self._online_shop

class Customer:
    def __init__(self, name, email, address):
        self._name = str(name)
        self._email = str(email)
        self._address = str(address)
        self.cart = []
        self.past_orders = []

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    @property
    def address(self):
        return self._address

# Example Usage

if __name__ == "__main__":
    shop = OnlineShop("Gadget World", "www.gadgetworld.com")
    p1 = ProductV2("Gaming Mouse Pro X", "Professional gaming mouse", 1290.0, shop)
    p2 = ProductV2("Mechanical Keyboard KX", "High-quality mechanical keyboard", 2590.0, shop)
    shop.register_product(p1)
    shop.register_product(p2)
    cus = Customer("John Doe", "john@example.com", "Bangkok, Thailand")
    shop.add_items_to_cart(cus, p1, 2)
    shop.add_items_to_cart(cus, p2, 1)
    print("Current cart:")
    for it in cus.cart:
        print(f"- {it['product'].name} x{it['quantity']}")
    order = shop.checkout(cus)
    if order:
        shop.order_tracking(cus, order["order_id"])