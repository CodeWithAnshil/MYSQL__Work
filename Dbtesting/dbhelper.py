import mysql.connector
import sys

class DBhelper:

    def __init__(self):
        try:
            self.conn = mysql.connector.connect(host="localhost", user="root", password="", database="hit-db-demo")
            self.mycursor = self.conn.cursor()
        except:
            print("Some error occured. Could not connet to database")
            sys.exit(0)
        else:
            print("Connected to Database")


    def register(self,name,password,email):
        try:
            self.mycursor.execute("""
                   INSERT INTO `user` (`id`, `name`, `password`, `email`) VALUES (NULL, '{}', '{}', '{}')
                   """.format(name,password,email))
            self.conn.commit()
        except:
            return -1
        else:
            return 1

    def login(self,email,password):
        self.mycursor.execute("""
                      SELECT * FROM user WHERE email LIKE '{}' and password LIKE '{}'
                    """.format(email, password))
        data = self.mycursor.fetchall()

        return data

