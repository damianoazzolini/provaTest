from main import calculate_order_total, Product

def test_1():
	order : 'list[Product]' = [
        Product("Scarpe", 25.0, 3),
        Product("Cappello", 15.0, 2)
    ]
	assert calculate_order_total(order, "", False) == 105

# def test_2():
# 	assert calculate_order_total(3,3,2) != 4

# def test_3():
# 	assert calculate_order_total(3,3,2) == 9


