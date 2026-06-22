class Product:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity

    def total_price(self):
        return self.price*self.quantity


class Bill:
    def __init__(self):
        self.products=[]

    def add_product(self,product):
        self.products.append(product)

    def generate_bill(self):
        subtotal=0

        print("\n------ BILL ------")
        print("Name\tPrice\tQty\tTotal")

        for product in self.products:
            total=product.total_price()
            subtotal+=total
            print(f"{product.name}\t{product.price}\t{product.quantity}\t{total}")

        tax=subtotal*0.18
        grand_total=subtotal+tax

        print("-------------------")
        print("Subtotal:",subtotal)
        print("Tax (18%):",round(tax,2))
        print("Grand Total:",round(grand_total,2))


bill=Bill()

bill.add_product(Product("Pen",10,5))
bill.add_product(Product("Book",50,2))
bill.add_product(Product("Pencil",5,10))

bill.generate_bill()