'''
Polymorphism --> Poly means many,morph -->forms

Method Overloading,Method Overriding,Operator Overloding..


#Hotstar -->Free User,Premium User,VIP User
class HotStar:
    """basic example to understand polymorphism"""
    def watch(self):
        print(f'welcome to hotstar home page.... content loading')
    def watch(self,movie):
        self.movie = movie
        print(f'loaded hotstar and watching {self.movie}')
user = HotStar()
#user.watch("Nikki")

#now we extend above method overloading case with default arguments
class HotStar:
    """MOL with default arguments"""
    def watch(self,movie=None):
        self.movie = movie
        if self.movie == None:
            print(f'welcome to hotstar home page.... content loading')
        else:
            print(f'watching {self.movie}')
user1 = HotStar()
user1.watch()
user1.watch("Nikki")
                


#Method Overloading with Variable length arguments usage
class HotStar:
    """MOL with *args usage"""
    def add_to_watchlist(self,*movies):
        print(f'Movies Added')
        for movie in movies:
            print(f'user watching {movie}')
user = HotStar()
user.add_to_watchlist("Leo","Vikram","Raajasaab","Itlu Arjuna")


#Method Overloading with type of arguments usage

class HotStar:
    """checking the type of arguments usage"""
    def movies_list(self,content):
        if isinstance(content,str):
            print(f'watching {content}')
        elif isinstance(content,list):
            print(f'Movies added')
            for movie in content:
                print(movie)
u1 = HotStar()
u1.movies_list("Vikram")
data = ["Leo","Vikram","Raajasaab","Itlu Arjuna"]
u1.movies_list(data)


#Above cases --> Method Overloading(Compile time Polymorphism)

#Method overriding -->Inheritance case (as when child class and parent class possess the same method)


class Free_User:
    """method overriding with hotstar scenario of different subscription plan"""
    def watch(self):
        print(f'watching free content with advertisements')
class VIP_User(Free_User):
    def watch(self):
         super().watch()
         print(f'watching premium content without advertisements')
class Premium_User(Free_User):
    def watch(self):
        super().watch()
        print(f'watching live content and premium movies')
u1 = VIP_User()
#u1.watch()
u2 = Premium_User()
u2.watch()


#if you can transform the above Hierarchical to multilevel
#premium user get all access...
#operator overloading --> +,-,*,/
#Magic methods / dunder methods


a = 15;b = 25
print(a+b)
print(a.__add__(35))
print("codegnan"+"python")
print("codegnan".__add__("Python"))

a = "codegnan is in vizag"
print(a)
print(a.__str__()) #it just returns same as above output

a [1,2,3,4];b = [3,4,5]
print(a+b) #merging
print(a.__add__(b))

'''

class WatchHistory:
    """Watch History"""
    def __init__(self,hours):
        self.hours = hours
    def __add__(self,other):
        return self.hours + other.hours
    def new(self):
        return f'watching content for  {self.hours} hours'

u1 = WatchHistory(100)
u2 = WatchHistory(50)
print(u1+u2)
print(u1.new(),u2.new())
















































