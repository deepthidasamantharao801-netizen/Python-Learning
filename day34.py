'''
#Now let us understand -->Method Overriding -->what if parent class and
#child has same instance method names,now it overrides so it avoid
#we can either change the method name or use super().method()

#Area Calculation scenarios

class Square:
    """Square Area Calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x = x #instance attributes
    #instance method
    def sarea(self):
        print(f'Area of Square is {self.x *self.x}')
class Rectangle(Square):
    """Rectangle is childclass"""
    def __init__(self,x,y):
        super().__init__(x) #calling superclass constructor
        self.y = y
    def rarea(self):
        print(f'Area of Rectangle is {self.x *self.y}')
cal = Rectangle(8,5)
#print(dir(cal))
cal.rarea()
cal.sarea()


class Square:
    """Square Area Calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x = x #instance attributes
    #instance method
    def area(self):
        print(f'Area of Square is {self.x *self.x}')
class Rectangle(Square):
    """Rectangle is childclass"""
    def __init__(self,x,y):
        super().__init__(x) #calling superclass constructor
        self.y = y
    def area(self):
        super().area() #calling superclass method
        print(f'Area of Rectangle is {self.x *self.y}')

f = Rectangle(8,5)
#f.area() in this case parent class method is overriden so we use super()
f.area()

x,y = map(float,input("Enter the values:").split(','))
result = Rectangle(x,y)
result.area()
'''

#Multiple Inheritance --> One child class acquiring propertied from
#multiple parent classes ... -->child(genes)-->Mother,Father
'''
class Baseclass1:
    pass
class Baseclass2:
    pass
class Baseclass3(Baseclass1,Baseclass2):
    pass


#whatsapp Scenario:

class Users:
    """Users with simple feature"""
    def send_message(self):
        print("sending message")
class Notifications:
    """User sending notifications"""
    def notification(self):
        print("notification sent")
class PremiumUsers(Users,Notifications):
    def premium(self):
        print("accessing premium features")
u1 = PremiumUsers()
u1.send_message()
u1.notification()
u1.premium()

'''

#Multiplelevel --> One class acquires properties from another classin level by level -->family tree
'''
class GrandParent:
     pass
class Parent(GrandParent):
     pass
class Child(Parent):
     pass
'''

class Users:
    def make_calls(self):
        print("making video calls")
class BusinessUsers(Users):
    def create_catalog(self):
        print("display catalog")
class VerifiedBusinessUsers(BusinessUsers):
    def verification_badge(self):
        print("blue tick verified")
user1 = VerifiedBusinessUsers()
user1.make_calls()
user1.create_catalog()
user1.verification_badge()
user2 = BusinessUsers()
user2.create_catalog()
user2.make_calls()































