#opertors:-

'''a=int(input("no :"))
b=int(input("no :"))
c=a+b
print(c)'''
#__________________________________________
#if else:-

'''age=int(input("enter the age:"))
if age>=18:
    print("welcome")
else:
    print("your age is less")'''


'''mark=int(input("Enter the your mark:"))
if mark>=90:
    print("A grade")
elif mark>=70 and mark<90:
    print("B grade")
elif mark>=50 and mark<70:
    print("c grade")
else:
    print("fail")'''


'''name=input("enter the name:")
password=int(input("enter the password:"))
if name=="jaGan" or password==12345:
    print("Welcome")
else:
    print("try")'''

'''year=int(input("enter the year:"))
if year%4==0 or (year%100!=0 and year%400==0):
    print("it is leap year")
else:
    print("not a leap year")'''
#___________________________________________________
#loops:-

'''num=int(input("enter the number:"))
for i in range(1,num+1):
    print(i)'''
    
'''num=int(input("enter the number:"))
for i in range(1,num+1):
    for j in range(1,i):
        print("*",end=" ")
    print()'''

'''count=10
while count>=1:
    print(count)
    count-=1'''
#__________________________________________________
#colltions:-

'''list1=[1,2,3,4,5,6]
odd=[]
even=[]
for i in list1:
    if i%2==1:
        odd.append(i)
    else:
        even.append(i)
print("odd -",odd)
print("even -",even)'''


'''my={"name":"jagan","age":22,"mark":81,"place":"vellore"}
print(my)
my.keys()
print(my.keys())'''


'''set1={1,2,3,4,5,1,2,3,}
print(set1)'''
#________________________________________________________
#funtion:-

'''def add():
    a=10
    b=20
    c=a+b
    print(c)
add()'''


'''def sub(a,b):
    c=a-b
    print(c)
a=20
b=10
sub(a,b)'''


'''def mul():
    c=a*b
    return c
a=10
b=10
mul=mul()
print(mul)'''


'''def div():
    a=4
    b=2
    c=a/b
    return c
div=div()
print(div)'''


'''def position1(name,phone):
    print("name :",name,"phone :",phone)
position1("jagan",6877335152)


def default1(user_id=12356,salary=25000):
    print("user_id :",user_id,"salray :",salary)
default1()


def named1(date,month,year):
    print("date",date,"month",month,"year",year)
named1(year=2002,date=9,month=12)


def variable1(*args):
    print(args)
print(55,67,98,123)'''

#________________________________________________________
#clss and object:-

'''class members:

    def member(self):
        self.name=input("enter the your name :")
        self.f_color=input("enter the your f_color :")
        self.place=input("enter the your place :")

    def display(self):
        print("your name:",self.name)
        print("your f_color:",self.f_color)
        print("your place:",self.place)

member1=members()
member1.member()
member1.display()'''


    



        


        
        
    





































