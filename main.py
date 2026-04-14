import sqlite3
import time

var=sqlite3.connect('dominos.db')

cor=var.cursor()
# name='ABC'
# password='abcd'
# result=cor.execute('SELECT CNAME,PASSWORD FROM CUSTOMER WHERE CNAME=? AND PASSWORD =?',(name,password))
# print(list(result))

# cor.execute('CREATE TABLE CUSTOMER (CNAME VARCHAR (50),PASSWORD VARCHAR(8),MAILID VARCHAR2(20),MOBILENUM INTEGER (10))')

# cor.execute("INSERT INTO CUSTOMER VALUES ('ABC','abc@123','abc11@gmail.com',2345678991)")


# name='ABCCC'
# o=cor.execute('SELECT CNAME FROM CUSTOMER WHERE CNAME=?',(name,))
# print(list(o))



menu_items = {
    "Veg": {
        "Margherita Pizza": 99,
        "Cheese n Corn Pizza": 169,
        "Peppy Paneer Pizza": 229,
        "Paneer Makhani Pizza": 249,
        "Veg Extravaganza Pizza": 299,
        "Farmhouse Pizza": 289,
        "Veggie Paradise Pizza": 259,
    },
    'Non-Veg':{
        'Barbeque Chicken Pizza' : 599
    }
    
    }

class Dominos:
    data={}
    food_items=None
    
    @staticmethod
    def signup():
        while True :
            name=input("Enter the username :")
            password=input('Enter the password :')
            email=input("Enter the email :")
            mobilenum=int(input("Enter the mobilenumber :"))
          
            result=cor.execute('SELECT CNAME FROM CUSTOMER WHERE CNAME=?',(name,))
            result=list(result)
            if len(result)==0:
                if len(str(mobilenum))==10:
                    query=cor.execute('INSERT INTO CUSTOMER VALUES (?,?,?,?)',(name,password,email,mobilenum))
                    print('SIGNUP SUCESSFULLY!!!')
                    print('NOW WE CAN DO LOGIN')
                    Dominos.login()

                    break
                else:
                    print('MOBILE NUMBER IS NOT CORRECT')

            else:
                print('Username exist already ')

    @staticmethod
    def login():
        while True:
            name=input("Enter the username :")
            password=input('Enter the password :')
            result=cor.execute('SELECT CNAME,PASSWORD FROM CUSTOMER WHERE CNAME=? AND PASSWORD =?',(name,password))
            result=list(result)
            if len(result)!=0:
                print('LOGIN DONE!!!!!')
                break
            else:
                print('INVALID CREDITANIALS')
    
    @staticmethod
    def menu():
        def option(section):
            for items,price in (menu_items[section].items()):
                print(f'{items} : Rs {price}')
    
        print('PRESS 1 FOR VEG', '\n','PRESS 2 FOR NONVEG')
        i=int(input("ENTER YOUR CHOICE : "))
        if i==1:
            option('Veg')
            Dominos.food_items='Veg'
        else:
            option('Non-Veg')
            Dominos.food_items='Non-Veg'

        
        while True:
            options=input(('Press Y for exit and N for add more item :'))
            if options=='N':
                food=input("Enter the item :")
                if food not in Dominos.data:
                    Dominos.data[food]=1
                else:
                    Dominos.data[food]+=1
            else:
                print('ITEMS ADDED TO CART SUCESSFULLY')
                break

    @staticmethod
    def cart():
        print('----------------------------')
        print('-------CART SUMMARY----------')
        print('ITEMS                  PRICE       QUANTITY ')
        for i in Dominos.data:
            print(
                i,
                Dominos.data[i] * menu_items[Dominos.food_items][i],
                Dominos.data[i]
            )




Dominos.menu()
Dominos.cart()