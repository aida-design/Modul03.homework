class Order:
    def __init__(self, product_name, quantity, price):
        self.product_name = product_name
        self.quantity = quantity
        self.price = price


class PriceCalculator:
    def calculate_total(self, order):
        return order.quantity * order.price * 0.9


class PaymentService:
    def process_payment(self, payment_details):
        print(f"Payment processed using: {payment_details}")


class NotificationService:
    def send_email(self, email):
        print(f"Confirmation email sent to: {email}")


order = Order("Laptop", 2, 500)
calculator = PriceCalculator()
print("Total price:", calculator.calculate_total(order))