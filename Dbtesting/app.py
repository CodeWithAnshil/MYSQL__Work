from dbhelper import DBhelper
import sys


class Flipkart:

    def __init__(self):
        self.db = DBhelper()
        self.menu()


    def menu(self):
        user_input = input("""
            1. Enter 1 to  register
            2. Enter 2 to login
            3. Anything alse to remove
            """)
        if user_input == "1":
            self.register()
        elif user_input == "2":
            self.login()
        else:
            sys.exit(1000)


    def register(self):
        name =input("Enter Your Name : ")
        email =input("Enter Your Email : ")
        password = input("ENter Your Password : ")

        responce = self.db.register(name,password,email)

        if responce:
            print("Registration Successful")
        else:
            print("Registration Failed")

        self.menu()



    def login(self):
        email = input("Enter your email : ")
        password = input("Enter your password : ")
        data = self.db.login(email,password)

        if len(data)==0:
            print("Invalid email/password")
        else:
            print("Hello ",data[0][1])



object1 = Flipkart()

