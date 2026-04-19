from db import get_connection

class BookCRUD:

    def addbook(self, book_id, title, author, price, quantity):
        self.conn = get_connection()
        cur =  self.conn.cursor()
        q="Insert into books values (%s,%s,%s,%s,%s)"
        cur.execute(q,(book_id, title, author, price, quantity))
        self.conn.commit()

        cur.close()
        self.conn.close()
        print("Book added!")

    def viewbooks(self):
        self.conn = get_connection()
        cur = self.conn.cursor()
        q="SELECT * FROM books"
        cur.execute(q)

        print("\nID | Title | Author | Price | Qty")
        print("*" * 50)

        for row in cur.fetchall():
            print(row[0], "|", row[1], "|", row[2], "|", row[3], "|", row[4])

        cur.close()
        self.conn.close()

    def updateprice(self, book_id, price):
        self.conn = get_connection()
        cur = self.conn.cursor()
        q="Update books Set price=%s Where book_id=%s"
        cur.execute(q, (price, book_id))
        self.conn.commit()

        cur.close()
        self.conn.close()
        print("Price updated!")

    def updatequantity(self, book_id, quantity):
        self.conn = get_connection()
        cur = self.conn.cursor()
        q="Update books Set quantity=%s Where book_id=%s"
        cur.execute(q, (quantity, book_id))
        self.conn.commit()

        cur.close()
        self.conn.close()
        print("Quantity updated!")

    def deletebook(self, book_id):
        self.conn = get_connection()
        cur =  self.conn.cursor()
        q="Delete from books Where book_id=%s"
        cur.execute(q, (book_id))
        self.conn.commit()

        cur.close()
        self.conn.close()
        print("Book deleted!")

    def searchbook(self, book_id):
        self.conn = get_connection()
        cur =  self.conn.cursor()
        q="Select * From books Where book_id=%s"
        cur.execute(q, (book_id))
        row = cur.fetchone()

        if row:
            print("\nFound:", row)
        else:
            print("Book not found!")

        cur.close()
        self.conn.close()

    def stocklow(self):
        conn = get_connection()
        cur = self.conn.cursor()
        q="Select * From books Where quantity < 5"
        cur.execute(q)

        print("\n⚠ Low Stock Books")
        print("-" * 40)

        for row in cur.fetchall():
            print(row)

        cur.close()
        self.conn.close()