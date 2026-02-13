#looping statement:-
#hello 1,..2,..3,..to,..hello 10.
'''count=1
while count<=10:
    print("hello",count)
    count+=1 #count=count+1
'''

#hello 10,..9,..8,..to,..1.
'''count=10
while count>=1:
    print("hello",count)
    count-=1 '''

#1 3 5 7 9 11 13 15
'''count=1
while count<=15:
    print(count)
    count+=2'''

#0 2 4 6 8 10 12 14 16 18 20
'''count=0
while count<=20:
    print(count)
    count+=2 '''

#1 2 3 4 6 7 8 9 10
'''count=1
while count<=10:
    if count !=5:
        print(count)
    count+=1 '''

#1 4 9 16 25
'''count=1
while count<=5:
        print(count*count)
        count+=1 '''

#1 1 2 3 3 5 4 7 5 9 6 11...<25
'''
a=1
b=1
while a<=13:
    print(a,b,end=" ")
    a+=1
    b+=2 '''


#for loop:-
'''name="jagan"
for x in name:
    print(x,end=" , ")'''


'''name="jagan"
count=0
letter=input("enter the letter : ")
for i in name:
    if i==letter:
        count+=1
print("total no number of letter : ",count)'''


#1 2 3 4 5 6 7 8 9 8 7 6 5 4 3 2 1
'''a=1
b=9
while a<=9:
    print(a,end=" ")
    a+=1
while b>=1:
    
    print(b,end=" ")
    b-=1'''

#1 1 4 8 9 27 16 64 25 125 <=125

'''a=1
b=1
while a<=5:
    print(a**2,b**3,end=" ")
    a+=1
    b+=1'''

#0 1 1 2 3 5 8 13 21...<=34
'''a=0
b=1
count=1
while count:
    c=a+b
    if c<=34:
        print(c,end=" ")
    a=b
    b=c
    count+=1'''


#0 1 1 2 3 5 8 13 21 total no is:54 
'''a=0
b=1
d=0
c=a+b
print(a,b,end=" ")
d=a+b
while c<=21:
    print(c,end=" ")
    d+=c
    a=b
    b=c
    c=a+b
print("total no is :",d)'''
#1 3 6 10 15 21 28 36 45 55
'''num=0
for i in range(1,11):
    num+=i
    print(num,end=" ")'''

'''or'''

'''a=1
b=2
while a>=1:
    print(a,end=" ")
    a+=b
    b+=1'''

#55 45 36 28 21 15 10 6 3 1
'''a=55
b=10
while a>=1:
    print(a,end=" ")
    a-=b
    b-=1'''


#1  2  3  3  2  1  4  5  6  6  5  4  7  8  9  9  8  7
'''a=1
b=3
c=4
d=6
e=7
f=9
while a<=3:
    print(a,end=" ")
    a+=1
while b>=1:
    print(b,end=" ")
    b-=1
while c<=6:
    print(c,end=" ")
    c+=1
while d>=4:
    print(d,end=" ")
    d-=1
while e<=9:
    print(e,end=" ")
    e+=1
while f>=7:
    print(f,end=" ")
    f-=1'''
# or

'''for i in range(1,3+1):
    print(i,end=" ")
for j in range(3,0,-1):
    print(j,end=" ")
for a in range(4,6+1):
    print(a,end=" ")
for b in range(6,3,-1):
    print(b,end=" ")
for c in range(7,9+1):
    print(c,end=" ")
for d in range(9,6,-1):
    print(d,end=" ")'''

#for:-
'''for i in "hello":
    print(i)'''
#range(startindex,endindex,inter)

'''for i in range(10):
    print(i) #0,1,2...9


for i in range(2,10):
    print(i) #2...9

for i in range(2,10, 2):
    print(i) #2, 4, 6, 8

for i in range(10,0,-1):
    print(i) #10,9,8,7...1'''

#leap year:-
'''start=int(input("Starting year :"))
end=int(input("Endind year :"))
for year in range(start,end+1):
    if(year%4==0):
        print(year,"leap year")'''


'''for i in range(1,4):
    for j in range(1,i+1): 
        print("*",end=" ")
    print()'''


'''for i in range(1,4):
    for j in range(2,i+1):
        print("*",end=" ")
    print(i)'''


'''for i in range(5,0,-2):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
else:
    print("jagadeeshwaran")'''


'''for i in range(1,4):
    for j in range(1,i):
        print("* *",end=" ")
    print(i,i)'''


    

    
    


    













    
    










