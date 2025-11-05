from OCP.exe_3.Notifier import Notifier
class EmailNotifier( Notifier):
    def __init__(self ,type_notifier):
        super(). __init__(type_notifier)

    def message(self):
        return f" you have a message from {self.type_notifier}"