'''
Encapsulation,Inheritance,Polymorphism
Abbstraction -->it is the process of hiding unnecessary and only
showing required details...it is mainly used in modules by taking
helpof built-in module -->abc module --> ABC class
it seperates what an object does from how it does,making large
codebases easier to understand,maintain and scale..
'''

#Now let us take a scenario of Instagram ->Upload photo,Video,
#make reel....
#it ensures all types follow same structure
import abc
#print(dir(abc))
from abc import ABC,abstractmethod
'''class Content(ABC): #ABC -->marks the class as an abstract class
    @abstractmethod #makes the method compusory for all child classes
    def upload(self):
        pass
class Photo(Content):
    def upload(self):
        print(f'photo is uploading')
        print(f'compressing photo')
        print(f'uploaded photo with captions')
    #pass    #it raises typeerror...
class Video(Content):
    def upload(self):
        print(f'video is uploaded')
        print(f'encoding the video')
        print(f'video is compressed without losing quality and uploaded')
    #pass
contents = [Photo(),Video()]
for content in contents:
    content.upload()

'''

'''from abc import ABC,abstractmethod
class Content(ABC): #ABC -->marks the class as an abstract class
    @abstractmethod #makes the method compusory for all child classes
    def upload(self):
        pass
class Photo(Content):
    def upload(self):
        print(f'photo is uploading')
        print(f'compressing photo')
        print(f'uploaded photo with captions')
    pass    #it raises typeerror...
class Video(Content):
    def upload(self):
        print(f'video is uploaded')
        print(f'encoding the video')
        print(f'video is compressed without losing quality and uploaded')
    #pass
photo = Video()
photo.upload()
'''

#payment scenario
from abc import ABC,abstractmethod
class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self,amount):
        pass #subclass must define different payment option
    def receipt(self,amount):
        #concrete method shared by all subclasses
        print(f'processed payment of {amount}')
class UPIPayment(PaymentProcessor):
    def pay(self,amount):
        print(f'Connecting to UPI gateway for {amount}')
        self.receipt(amount)
class CardPayment(PaymentProcessor):
    def pay(self,amount):
        print(f'Authorizing Card for {amount}')
        self.receipt(amount)
upi = UPIPayment()
upi.pay(1000)
card =CardPayment()
card.pay(5500)

#Abstraction -->hides implementation functionality and shows only relevant
#what the object does
#Encapsulation --> Bundles the data and methods together while
#restricting direct access.. -->




