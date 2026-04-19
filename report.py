from db import get_connection

class Report:

    def total_stock_value(self):
        self.conn = get_connection()
        cur =  self.conn.cursor()
        q="Select Sum(price * quantity) from books"

        cur.execute(q)
        total = cur.fetchone()[0]

        print("\nTotal Stock Value =", total)

        cur.close()
        self.conn.close()