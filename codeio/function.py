#Function:-
'''def my():
    name="jagan"
    city="vellore"
    phone=6877335152
    print(f"my name is {name} and i am from {city} my number is {phone}")
print("it my self")
my()'''



'''def greet():
    name=input("enter your name:")
    print("Good Morning",name)
greet()'''

#void function:-
'''def add():
    a=int(input())
    b=int(input())
    print(a+b)
    return a+b
sum1=add()
print(sum1)
add()'''
#unvoid function:-
def add(a,b):
    return(a+b)
def sub(a,b):
    return(a-b)
def mul(a,b):
    return(a*b)

a=int(input())
b=int(input())

sum1=add(a,b)
sub1=sub(a,b)
mul1=mul(a,b)
print(sum1, sub1, mul1)


'''def area(l,b):
    return(l*b)
l=int(input("enter the length:"))
b=int(input("enter the width:"))
area1=area(l,b)
print("area of rectangle:",area1)'''

#Positional Argument
'''def area(l,b): #parameters
    return(l*b)
area1=area(5,5) #arguments
print("area of rectangle:",area1)'''

#Keyword Argument
'''def add(a,b):
    return(a-b)
add1=add(b=5,a=3)
print(add1)'''

#Default Argument
def add(a,b=2):
    return(a+b)
add1=add(4)
print(add1)




