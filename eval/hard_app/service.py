from repository import find_product, reserve

DISCOUNT_PERCENT = 10


def order_total(items):
    total = 0
    for name, quantity in items:
        product = find_product(name)
        total += product["price_cents"] * quantity
    return total


def apply_discount(total_cents):
    return total_cents - total_cents * DISCOUNT_PERCENT // 100


def place_order(items):
    for name, quantity in items:
        if not reserve(name, quantity):
            return False
    return True