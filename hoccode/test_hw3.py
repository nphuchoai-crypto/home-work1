from hw3 import Product, Customer, Order
from decimal import Decimal

def test_calculate_total_no_discount():

    customer1 = Customer(customer_id=1, name="Phúc Hoài")

    product1 = Product(
    product_id=101,
    name="Máy hút bụi",
    price="100"    
)
    product2 = Product(
    product_id=102,
    name="Cân điện tử",
    price="50"
)

    order1 = Order(order_id= 1001, customer=customer1)
    order1.add_item(product1,2)
    order1.add_item(product2,1)
    assert order1.calculate_total() == Decimal('250.00')

def test_calculate_total_with_discount():
    customer2 = Customer(customer_id=2, name="Lệ Anh")

    product3 = Product(
        product_id=103,
        name="Loa Edifier",
        price="300"
    )
    product4 = Product(
        product_id=104,
        name="Chuột Logitech",
        price="200"
    )
    order2 = Order(order_id= 1002, customer=customer2)
    order2.add_item(product3,2)
    order2.add_item(product4,1)
    order2.apply_discount("10") 
    assert order2.calculate_total() == Decimal("720.00")

def test_calculate_total_rounding():
    customer3 = Customer(customer_id=3, name="Steve Jobs")
    product5 = Product(
        product_id=105,
        name="Mac book pro",
        price="19.99"    
    )
    order3 = Order(order_id= 1003, customer=customer3)
    order3.add_item(product5,3)
    order3.apply_discount("15")
    assert order3.calculate_total() == Decimal("50.97")