class Product:
    def __init__(self):
        self.product_id = ""
        self.product_name = ""
        
class Price:
    def __init__(self):
        self.price = 0.0
        self.quantity = 0

class Billing(Product, Price):
    def __init__(self):
        Product.__init__(self)
        Price.__init__(self)
        self.total = 0.0
        
    def input_product_details(self):
        self.product_id = input("Enter Product ID: ")
        self.product_name = input("Enter Product Name: ")
        self.price = float(input("Enter price: "))
        self.quantity = int(input("Enter Quantity: "))
        
    def calculate_total(self):
        self.total = self.price * self.quantity
        
    def display_bill(self):
        print("\n" + "=" * 25)
        print("       BILLING INVOICE")
        print("=" * 25)
        print(f"Product ID: {self.product_id}")
        print(f"Product Name: {self.product_name}")
        print(f"Price: ${self.price:.2f}")
        print(f"Quantity: {self.quantity}")
        print("-" * 25)
        print(f"Total Amount: ${self.total:.2f}")
        print("=" * 25)
        
if __name__ == "__main__":
    my_bill = Billing()
    my_bill.input_product_details()
    my_bill.calculate_total()
    my_bill.display_bill()