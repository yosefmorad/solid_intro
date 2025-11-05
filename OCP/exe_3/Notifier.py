from abc import ABC ,abstractmethod
class Notifier:
    def __init__(self ,type_notifier):
        self.type_notifier = type_notifier

    @abstractmethod
    def message(self):
        pass