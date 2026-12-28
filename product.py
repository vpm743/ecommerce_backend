def create_product(name: str , price: float , quantity: int ) -> dict:
    if price<= 0:
        raise ValueError("Price must be greater than zero")
    if quantity<=0:
        raise ValueError("Quantity must be greater than zero")
    return{
        "name": name,
        "price": price,
        "quantity": quantity
    }


def calculate_product_total(product:dict) -> float:
    return product["price"] * product["quantity"]