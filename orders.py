menu = {"burger": 1200, "chips": 450, "coke": 250, "pizza": 1400, "water": 150}

def order_total(order, menu):
	"""Calculate order total.

	Args:
		order: Dictionary mapping menu items to quantity
		menu: Dictionary mapping product name to price in cents

	Returns:
		Total price of order in cents
	"""

	total = 0
	for item, quantity in order.items():
		validate_order_item(item, quantity, menu)
		total += menu[item] * quantity
	return total


def validate_order_item(item, quantity, menu):
	"""Validate single order item.

	Raises:
		TypeError: If order quantity is not an integer
		ValueError: If order quantity is not positive
			Or if the product is missing from the menu
	"""

	if type(quantity) is not int:
		raise TypeError(f"Invalid quantity type for {item}. Must be integer, received {type(quantity).__name__}")
	if quantity <= 0:
		raise ValueError(f"Invalid quantity for {item}: must be positive integer, received {quantity}")
	if item not in menu:
		raise ValueError(f"{item} not in menu")
