'''operators
------------------
symbols used for arithmetic and logical operations

types based on functionality
---------------------------------------
1. arithmetic +, -, *, /, %, //, **
2. assignment =
3. arithmetic assignment +=, -=, *=, /=, %=
4. relational >, <, >=, <=, ==, !=  [ comparison operator ]
5. logical and, or, not
6. membership in, not in

a = 10
b = 3

c=a+b
print( '+', c ) # 13


d = a / b
print(' / ', d) # 10 / 3 = 3.33  / - quotient

e = a // b
print(' // ', e) # 10 // 3 = 3  // - integer quotient

f=10 % 3
print(' % ', f)  # 10 % 3 = 1  % - remainder

g=a ** b          # 10**3 = 10*10*10 = 1000
print(' ** ', g)

print(3%10) # 3

print(3//10) 

a=10'''



'''relational
--------------------

mark = int( input('enter ur mark'))

if mark>=35:
    print('pass')
else:
    print('fail')



mark = int( input('enter ur mark'))

if mark == 100:
    print('centum')
else:
    print('not centum ')



carprice = int( input('enter car price'))
bikeprice= int( input('enter car price'))

if carprice!=bikeprice:
    print('statement is true')
else:
    print('some cases, statement is false')'''




'''a=10
b=5
#a+=b #a=a+b
a-=b #a=a-b
print('a= ',a, ' b = ', b) #a=15, b=5 , -= a=5, b=5'''

'''logical
------------

number = int( input('enter the number'))

if number>=1 and number<=100:
    print(' it lies between 1 to 100 ')
else:
    print('does not between 1 to 100 ')


or
 if anyone condition gets true, the end result ll become true

choice = input('do u wan to continue y/n')

if choice == 'y'  or choice=='Y':
    print(' yes. continue')
else:
    print(' thank u')



not - inverse

choice = input('do u wan to continue y/n')

if not( choice == 'y'  or choice=='Y'):
    print(' yes. continue')
else:
    print(' thank u')'''


'''membership
------------------
booklist = 'tamil engli maths science'
subject = input('enter the book name')

if subject in booklist:
    print(' book is available')
else:
    print(' book is not available ')
    
booklist = 'tamil engli maths science'
subject = input('enter the book name')

if subject  not in booklist:
    print(' the book name can be added into the list')
else:
    print(' book is already exist ')'''
    


'''based on no operands
----------------------------
binary operators - two operands - +, -, *, /, % - a + b - two operands '''





'''namelist="arun,kali,jagan"
name=input("Enter your name:")
if name in namelist:
    print("welcome to our webpage",name,"mass")
else:
    print("getout fram the webpage")'''



'''username=input("enter user name:")
password=int(input("enter your password:"))
if username=="jagan" and password==123456789:
             print("welcome")
else:
    print("try")
'''
'''
bikecolor=input("enter the color:")
if bikecolor=="red" or bikecolor=="black":
    print("avaiable")
else:
    print("chose red or black")
    bikecolor=input("enter the color:")
    if  bikecolor=='red' or bikecolor=='black':
        print('color is matched')
    else:
        print('not have the color')
'''
'''username='arunkumar'
print(username[0])
num=100000000
print(num%10)'''




































