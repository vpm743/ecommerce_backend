def calculate_subtotal(*product_total: float) -> float:
    return sum(product_total)

def apply_discount(ammount:float , discount: float=0)->float:
    if not 0<=discount<=100:
        raise ValueError("Discount must be between 0 and 100")
    return ammount -( ammount*discount/100)

def calculate_tax(amount:float , tax_rate:float = 18) -> float:
    return amount*tax_rate/100

def calculate_final_ammount(amount:float, tax_rate:float=18)-> float:
    tax = calculate_tax(amount,tax_rate)
    return amount+tax_rate

def create_order(user:dict, *products:dict, discount:float = 0)->dict:
    if not products:
        raise ValueError("Order must contain at least one product")

    product_totals =[]

    for product in products:
        total = product["price"] * product["quantity"]
        product_totals.append(total)

    subtotal=calculate_subtotal(*product_totals)
    discounted_amount = apply_discount(subtotal,discount)
    final_amount = calculate_final_ammount(discounted_amount)

    return {
        "customer" : user["name"],
         "products": products,
        "subtotal": subtotal,
        "discount": discount,
        "final_amount": final_amount
    }