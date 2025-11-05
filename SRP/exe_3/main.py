from SRP.exe_3.class_order import Order
from SRP.exe_3.Invoice_printer import InvoicePrinter
order = Order(["milk" , "banana"] ,12)
print(InvoicePrinter.printer(order.items ,order.total_price))

