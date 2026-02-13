#oops
'''class bike:

    def model(self):
        self.bike_name = input('Enter bike name: ')
        self.bike_budget = int(input('Enter the budget: '))
        self.bike_type = input('Enter the bike type: ')

    def display(self):
        print('Bike name:', self.bike_name)
        print('Bike Budget:', self.bike_budget)
        print('Bike type:', self.bike_type)


b1 = bike()
b1.model()
b1.display()

b2 = bike()
b2.model()
b2.display()'''

#constructor:-
'''class math:
    def __init__(self):
        self.a=100
        self.b=200

    def add(self):
        self.c=self.a+self.b
        print("add value of a and b is:",self.c)

m1=math()
m1.add()'''

#constructor with parameter:-
'''class math:
    def __init__(self,x,y):
        self.a=x
        self.b=y

    def add(self):
        self.c=self.a+self.b
        print("add value of a and b is:",self.c)

m1=math(100,200)
m1.add()

m2=math(300,200)
m2.add()'''

#inheritance:-
'''class math:
    def __init__(self):
        self.a=100
        self.b=50
    def add(self):
        self.c=self.a+self.b
        print("add is :",self.c)
class math_sub(math):
    def sub(self):
        self.c=self.a-self.b
        print("sub is :",self.c)
num=math_sub()
num.add()
num.sub()'''

#mutiple inheritance:-
'''class math:
    def __init__(self):
        self.a=20
        self.b=10
class add(math):
    def addd(self):
        self.c=self.a+self.b
        print(self.c)
class math_subsub(add):
    def subb(self):
        self.j=self.a-self.b
        print(self.j)
maths=math_subsub()
maths.addd()
maths.subb()'''

    
        
'''class sch:
    def school(self):
        self.mark=478
        print("school mark is :",self.mark)
        self.running=100
class coll(sch):
    def college(self):
        self.marks=524
        print("college mark is :",self.marks)
class all2(coll):
    def myy(self):
        self.mar=self.mark+self.marks
        print("total mark :",self.mar,"running",self.running)
        
jagan=all2()
jagan.college()
jagan.school()
jagan.myy()'''

#module:-
#----------------------
#import module1
#import module1 as m
#from module1 import element,student
#from module1 import *
'''print(module1.element)

module1.add(100,200)

s1=module1.student()
s1.getdetails()
s1.printdetails()'''

#------------------polinamesm-------------------------

#function overloding:-
'''class deve1:
    def circule(self):
        print("it is circule")
    def square(self):
        print("it is square")
class deve2(deve1):
    def circule(self):
        print("it is the circule")
my=deve2()
my.circule()
my.square()'''


'''class car:
    def swift(self):
        self.no_of_wheels=4
        self.person=5
        self.price=1200000
        print("swift",self.no_of_wheels,self.person,self.price)
    def scorpio(self):
        self.no_of_wheels=4
        self.person=7
        self.price=2400000
        print("scorpio",self.no_of_wheels,self.person,self.price)

class cars(car):
    def swift(self):
        self.price=1300000
        print("swift",self.price)

mycar=cars()
mycar.swift()'''

#Abstract 
'''from abc import ABC,abstractmethod
class teamlead(ABC):
    @abstractmethod
    def drawcircule(self):
        pass
    @abstractmethod
    def drawsquare(self):
        pass

class teammember(teamlead):
    def drawcircule(self):
        print("code to draw circle")
    def drawsquare(self):
        print("code to draw square")

obj=teammember()
obj.drawcircule()
obj.drawsquare()'''


'''from abc import ABC,abstractmethod
class scholl(ABC):
    @abstractmethod
    def mark10(self):
        pass
    @abstractmethod
    def mark12(self):
        pass
class college(scholl):
    def mark10(self):
        self.mark=311
        print(self.mark)
    def mark12(self):
        self.mark=480
        print(self.mark)
    
my=college()
my.mark10()
my.mark12()'''





    



