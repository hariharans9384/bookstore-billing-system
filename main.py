from login import *
from crud import BookCRUD
from report import Report
from bills import *
try:
   log = Login()

   print("1. Signup\n2. Signin")
   ch = int(input("Enter choice: "))

   if ch == 1:
     usernmame=input("Username: ")
     password=input("Password: ")
     log.signup(usernmame,password)

   elif ch == 2:
     usernmame=input("Username: ")
     password=input("Password: ")
     value=log.signin(usernmame,password)

   if value:
    b = BookCRUD()
    r = Report()
    bill = Billing()

    while True:
        print("\n==== BOOK STORE ====")
        print("1.Add Book\n2.View\n3.Update Price\n4.Update Qty")
        print("5.Delete\n6.Search\n7.Stock Value")
        print("8.Low Stock\n9.Sell Books\n10.Exit")

        c = int(input("Enter choice: "))

        if c == 1:
           
            id=int(input("ID: ")),
            Title=input("Title: "),
            Author= input("Author: "),
            Price=float(input("Price: ")),
            Qty=int(input("Quantity: "))
            b.addbook(id,Title,Author,Price,Qty)
            

        elif c == 2:
            b.viewbooks()

        elif c == 3:
            b.updateprice(id, Price)

        elif c == 4:
            b.updatequantity(id, Qty)

        elif c == 5:
            b.deletebook(id)

        elif c == 6:
            b.searchbook(id)

        elif c == 7:
            r.total_stock_value()

        elif c == 8:
            b.stocklow()

        elif c == 9:
            bill.sellbook()

        elif c == 10:
            print("Exiting...")
            break


except Exception as e:
        print(e)        