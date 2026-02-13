#For loop:-
'''name="Jagan"
for i in range(10):
    print(name)'''


'''for i in range(10,50,2):
    print("even :",i,"  odd_number :",i+1)'''

'''for i in range(5,11,2):
    print(i)'''#output: 5 7 9

#Reverse
'''for i in range(50,0,-1):
    print(i)'''

#while loop:-
'''i=0
while i<10:
    print(i)
    i=i+1'''

'''i=1
while (i<=5):
    print("jagan")
    i+=1'''

#Jump statements:-

#1 2 3 4 6 7 8 9 10
'''for i in range(1,11):
    if i==5:
        continue
    print(i,end=" ")'''

#1 2 3 4
'''for i in range(1,11):
    if i==5:
        break
    print(i)'''

#Nested loop:-
'''num=int(input("enter number :"))
for i in range(1,num+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print("\n")'''

'''n=4
for i in range(n):
    for j in range(n):
        j+=1
        print("*",end=" ")
    print()'''
                   
    
