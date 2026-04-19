from db import get_connection
from csv import *
from datetime import datetime
from crud import BookCRUD

class Billing:
    

    def sellbook(self):
        self.conn = get_connection()
        cur = self.conn.cursor()

        cart = []
        grand_total = 0
        order_id = datetime.now().strftime("%Y%m%d%H%M%S")

        while True:
            book_id = int(input("Book ID: "))
            qty = int(input("Quantity: "))
            q="Select title, price, quantity from books Where book_id=%s"
 
            cur.execute(q,book_id)
            data = cur.fetchone()

            if not data:
                print("Book not found!")
                continue
               
                
                

            title, price, stock = data

            if qty > stock:
                print("Not enough stock!")
                continue

            total = price * qty
            grand_total += total

            cart.append([order_id, book_id, title, price, qty, total])
              
            q="Update books Set quantity=%s Where book_id=%s"

            
            cur.execute(q,(stock - qty, book_id))
            q="Update books Set quantity=%s Where book_id=%s"

           
            cur.execute(q,(order_id, book_id, title, price, qty, total, datetime.now()))

            self.conn.commit()

            ch = input("Add more? (y/n): ")
            if ch.lower() != 'y':
                break

       
        filename = f"bill_{order_id}.csv"
        f=open(filename, "w", newline="")
        m = writer(f)
        m.writerow(["OrderID","BookID","Title","Price","Qty","Total"])
        m.writerows(cart)
        m.writerow(["","","","","Grand Total", grand_total])

        print("Bill generated:", filename)
        print("Grand Total:", grand_total)