menu = {"burger": 1200, "chips": 450, "coke": 250, "pizza": 1400, "water": 150}

def order_total(order, menu):
	"""Return the total of an order"""
	total = 0

	for item, quantity in order.items():
		if item in menu:
			total += menu[item] * quantity
		else:
			return item + " not in menu"

	return total
