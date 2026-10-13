PRODUCTS = {
    "apple": {"price_cents": 120, "stock": 10},
    "pear": {"price_cents": 150, "stock": 0},
}


def find_product(name):
    return PRODUCTS.get(name)


def reserve(name, quantity):
    product = PRODUCTS[name]
    if product["stock"] >= quantity:
        product["stock"] -= quantity
        return True
    return False