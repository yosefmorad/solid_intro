from abc import ABC, abstractmethod
class Payment(ABC):
    def __init__(self ,pay_type):
        self.pay_type = pay_type

    @abstractmethod
    def pay(self):
        pass