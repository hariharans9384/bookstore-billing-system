from db import get_connection



class Login:
   

    def signup(self, user, pwd):
        self.conn = get_connection()
        cur = self.conn.cursor()
        q="Insert into users Values (%s,%s)"
        cur.execute(q,(user, pwd))
        self.conn.commit()
        print("Signup successful!")

    def signin(self, user, pwd):
        self.conn = get_connection()
        cur =  self.conn.cursor()
        q="Select * from users Where username=%s AND password=%s"
        cur.execute(q,(user, pwd))
        data=cur.fetchone()
        
        if data:
            print("Login Success!")
            return True
        else:
            print("Invalid Login!")
            