def calculate_total(price, quantity):
    return price * quantity


def calculate_discount(total, discount):
    return total - (total * discount / 100)