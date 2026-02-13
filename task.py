'''choice="continue"
while choice =="continue":
    choice=input("choice any one in[continue,number,count,stop] :")
    if choice=="go":
        print("Chennai")
        choice="continue"
    elif choice=="number":
        print(18)
        choice="continue"
    elif choice=="stop":
        choice="stop"
        print("Thank you")'''

#task 2:
'''choice="continue"
while choice =="continue":
    choice=input("choice any one in[continue,number,count,stop] :")
    if choice=="go":
        print("Chennai")
        choice="continue"
    elif choice=="number":
        print(18)
        choice="continue"
    elif choice=="stop":
        choice="stop"
        print("Thank you")'''
        


#task 3:
'''index2 = position-1 #index=3
index1 = 0

z=index2
while z<5:
    print( elements[z], end="  ")
    z+=1  # 3, 4

while index1< index2:
    print(elements[index1], end=" ")
    index1+=1

elements=[80, 63, 44, 99, 83, 100]

big=elements[0]

for elmnt in elements:
    if elmnt>big:
        big=elmnt #big=100

print( ' biggest number ', big )'''


#task 4:
'''user3=0
while user3 !=10:
    user=int(input("enter the one number :"))
    user1=int(input("enter the another number :"))
    user2=int(input("enter the another number :"))
    user3=user+user1+user2
    if user3<5:
        print("red")
    elif user3==5:
        print("yellow")
    elif user3>5 and user>10:
        print("green")
    elif user3==10:
        print("stop")'''

#1 2 2 3 3 3 4 4 4 4 5 5 5 5.....upto 9
'''for i in range(1,9+1):
    for j in range(i):
        print(i,end=" ")'''

#* * 3 * * 6 * * 9 * * upto=30
'''for i in range(3,31,3):
    print("* *",i,end=" ")'''


#1      5       1
        
#  2  4   4   2

#    3      3

'''for i in range(1,6,4):
    print(i,"       ",end=" ")
for j in range(1,2):
    print(j)
for k in range(2,5,2):
    print(" ",k,"  ",end=" ")
for l in range(4,0,-2):
    print(l,"  ",end=" ")
for m in range(3,6,3):
    print(m," ")
for n in range(3,6,3):
    print("         ",n)'''











        

