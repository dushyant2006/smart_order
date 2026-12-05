from werkzeug.urls import url_quote

def encode_order_name(name):
    return url_quote(name)

def calculate_total(price, quantity):
    return price * quantity

def validate_quantity(quantity):
    return isinstance(quantity, int) and quantity > 0
