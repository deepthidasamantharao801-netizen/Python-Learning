'''

OOP --> object oriented programming it is a paradigm that organizes
software design around objects rather than functions and logic..
An Object is an entity which consists of
--->Attributes(Data) -->Properties or characteristics of the object
--->Methods(behaviour) :Functions or actions that object can perform

OOP focuses on creating reusable,scalable,modular and maintainable code..

A class is a blueprint of an object

Features of OOP --> Encapsulation,Inheritance,Polymorphism and Abstraction..

Syntax:
class Class_Name:
    """Doc String"""
    attributes (variables)
    ...........
    ............
    def fname(self): #behaviour
        .......
        .......
obj = Class_Name()
'''
#wooden chair -> chair as object,class(blueprint which includes
#complete dimensions),carpenter-->user,materials,wood-->memory

#Ecommerce Platform --> Mobiles,laptops -->price,features,reviews
#we define methods -->features(),price(),reviews()

'''

class Product:
    """Product class with attributes and methods"""
    name = "Laptop"
    price = 50123.45
    quantity = 10
    #Methods(Functions)]
    def display(self):
        print(f'Product name is {self.name},price is {self.price} and \ Quantity is {self.quantity}')
#An object is an instance of an class
product1 = Product()
print(product1)
print(product1.name,product1.price,product1.quantity)
product1.display()
product2 = Product()
product2.display() #result is same as we have taken class variables
#Modifying attributes --> in the below order we can create any..
product2.name = "Iphone"
product2.price = 55000
product2.quantity = 2
product2.display()

'''

class Product:
    """Usage of class with attributes"""
    platform = "Amazon" #class attribute
    def store_products(self,name,price):
        self.name = name
        self.price = price
    def display_products(self):
        print(f'Product Name is {self.name}')
        print(f'Product price is {self.price}')

Mobiles = Product()
print(dir(Mobiles))
print(Mobiles.platform)
Mobiles.store_products("Iphone",55000)
Mobiles.display_products()
Mobile2 = Product()
Mobile2.store_products("One Plus",35000)
Mobile2.display_products()
print(Mobiles.__dict__)
print(Mobile2.__dict__)
#Take dynamic data from user
for i in range(5):
    name = input("Enter the Product name:")
    price = float(input("Enter the price:"))
    Mobiles = Product()
    Mobiles.store_products(name,price)
    Mobiles.display_products()
    print(Mobiles.__dict__)






























