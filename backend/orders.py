import requests

from jinja2 import Environment
from werkzeug.urls import url_quote_plus

class OrderService:

    def __init__(self):
        self.orders = []

    def create_order(self, product, quantity):
        order = {
            "id": len(self.orders) + 1,
            "product": product,
            "quantity": quantity,
            "reference": url_quote_plus(product)
        }

        self.orders.append(order)
        return order

    def get_orders(self):
        return self.orders

    def generate_summary(self, order):
        environment = Environment()

        template = environment.from_string(
            "Order {{ id }}: {{ product }}"
        )

        return template.render(**order)

    def check_service(self, url):
        response = requests.get(url, timeout=5)
        return response.status_code
