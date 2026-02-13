#no para and no return type
'''def my():
    name="jagan"
    color="blue"
    print(name,color)
    
my()  #function call


#with para and no return type
def add(a,b): #formal parameter
    c=a+b
    print(c)

a=100
b=200
add(a,b)  #actcal parameter


#with para and with return type
def sub(a,b):
    c=a-b
    return c

a=200
b=100
result=sub(a,b)
print(result)


#no para and with return type
def mul():
    c=a*b
    return c

a=10
b=20
result1=mul()
print(result1)    
'''
# 1
'''def odd():
    num=int(input("no:"))
    if num%2==1:
        print("odd")
    else:
        print("even")
odd()

# 2
def even(num1):
    if num1%2==1:
        print("odd")
    else:
        print("even")
num1=int(input("no:"))
even(num1)

# 3
def oe(num2):
    if num2%2==1:
        return "odd"
    else:
        return "even"
num2=int(input("no:"))
result=oe(num2)
print(result)

#4
def eo():
    if num3%2==1:
        return "odd"
    else:
        return "even"
num3=int(input("no:"))
result1=eo()
print(result1)'''


# 1
'''def leap():
    year=int(input("no"))
    if year%400==0 or (year%4==0 and year%100==0):
        print("leap yaer")
    else:
        print("not year")
leap()'''

# 2
'''def leap1(year):
    if year%400==0 and (year%4==0 or year%100==0):
        print("leap year")
    else:
        print("not year")
year=int(input("no:"))
leap1(year)'''

# 3
'''def leap(year):
    if year%400==0 and (year%4==0 or year%100==0):
        return "leap year"
    else:
        return "not year"
year=int(input("no:"))
result=leap(year)
print(result)'''

#4
'''def leap():
    if year%100==0 and (year%4==0 or year%400==0):
        return "leap year"
    else:
        return "not year"
year=int(input("no:"))
result=leap()
print(result)'''


#1
'''def user():
    name=input(":")
    password=input(":")
    if name=="jagan" and password=="1234":
        print("ok")
    else:
        print("try")
user()

# 2
def user(name,password):
    
    if name=="jagan" and password=="1234":
        print("ok")
    else:
        print("try")
name=input(":")
password=input(":")
user(name,password)

#3
def user(name,password):
    
    if name=="jagan" and password=="1234":
        return "ok"
    else:
        return "try"
name=input(":")
password=input(":")
result=user(name,password)        
print(result)

# 4
def user():
    
    if name=="jagan" and password=="1234":
        return "ok"
    else:
        return "try"
name=input(":")
password=input(":")
result=user()        
print(result)'''


# 1)
'''def position(a,b):
    print(a,b)
position(10,20)

# 2)
def default(a=20,b=10):
    print(a,b)
default()

# 3)
def named(name,roll,mark):
    print(name,roll,mark)
named(mark=55,roll=31,name="jagan")

# 4)
def variable(*args):
    print(args)
variable(56,78,231,54)

# or
def variable(**args):
    print(args)
variable(name="jagan",mark=56,salary=25000)


result = lambda a:a*100
print(result(10))

result1=lambda a,b:a*b
res=result1(100,200)
print(res)'''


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
print(55,67,98,123)


result1=lambda a,b:a+b
res=result1(100,200)
print(res)'''

'''user=input("enter the fruits name:")
fruitslist={'orange':100, 'grapes':120, 'apple':180}
for i,j in fruitslist.items():
    if user == i:
        print(i,"--",j)'''



'''lst={'rollno':1,'name':'aaa','address':{'doorno':1,'street':'first street','city':'chennai'}}

print(lst['address']['city'])'''

'''for i in range(4,1,-1):
    for j in range(1,i):
        print(j,end=" ")
    print()'''

'''num=int(input("no :"))
count=0
for i in range(1,num+1):
    if num%i==0:
        count+=1
if count==2:
    print("prime")
else:
    print("not")'''

    































