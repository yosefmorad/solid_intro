from OCP.exe_2.payment import Payment
class CreditCardPayment(Payment):
    def __init__(self ,pay_type ,amount):
        super().__init__(pay_type)
        self.amount = amount

    def pay(self):
        return f"you pay with{self.pay_type} ,amount:{self.amount} shkel"


