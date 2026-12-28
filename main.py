from user import create_user
from product import create_product
from order import create_order

customer = create_user(
    name="Ved",
    email="ved@gmail.com"
)

laptop = create_product(
    "Laptop",
    50000,
    1
)

mouse = create_product(
    "Mouse",
    1000,
    2
)

keyboard = create_product(
    "Keyboard",
    2000,
    1
)

order = create_order(
    customer,
    laptop,
    mouse,
    keyboard,
    discount=10
)


print(order)