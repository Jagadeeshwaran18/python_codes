#collections:-
#---------------list----------------------:-
"list=[10,20,30,40,50]"

#print(list)
'''for element in list:
    print(element)'''

#print("no of element:",len(list))

#usingin loop:-
'''elements = [10,20,30,40,50]
count = 0
for elmnt in elements:
    count+=1
i=0
while i<count:
    print( elements[i])
    i+=1'''

#add one value:-
'''print("before",list)
list.append(60)#or insert--->used to add using index value .insert(0)
print("after",list)'''

#remove one value:-
'''print("before",list)
list.remove(60)  # or pop--->used to remove using index value .pop(0)
print("after",list)'''

#index:-
'''num=[10,20,30,40,50,60,70,80]
print(num[2])'''

#slicing:-
#num=[10,20,30,40,50,60,70,80]
#print("element[2:6]",num[2:6])
#print("element[0:8:2]",num[0:8:2])
#print("element[2:]",num[2:])
#print("element[0::2]",num[0::2])
#print("element[:8:2]",num[0:8:2])
#print("element[-8:-3]",num[-8:-3])
#print("element[-8:-3:2]",num[-8:-3:2])


#it is even: 0,it is odd: 1,it is even: 2,it is odd: 3,it is even: 4.
'''list=[0,1,2,3,4,5,6,7,8,9,10]
count1=0
count2=0
for i in range(len(list)):
    if i%2==0:
        print("it is even:",i)
        count1+=1
    else:
        print("it is odd:",i)
        count2+=1
print("no of odd number:",count1)
print("no of even number:",count2)'''

#-----------------------

'''element=["apple","orange","grapes"]
price=[200,120,100]
found=False
index=0
count=0
user=input("enter the name:")
while count<len(element):
    if element[count]==user:
        index=count
        found=True
        count+=1
if found:
    print("fruit is availbale",price[index])
else:
    print("fruit is not availbale")'''

#---------------Tuple-----------------------

'''element=(10,20,30,40)
print(element)

element1=(10,2.0,"jagan",True)
print(element1)

element2=(10,20,30,40,10,20)
print(element2)

element3=(10,20,30,40)
print(element3[1])'''

'''element=(10,20,30,40,50)
count=len(element)-1
while count>=0:
    print(element[count])
    count-=1'''

'''element=(10,20,30,40,50,60,70,80)
print(element[-1:-9:-1])
print()'''

'''lists=[10,20,30,40,50,60,70,80,90,100]
count=0
while count<len(lists):
    if lists[count]==20:
        lists[count]=200
    elif lists[count]==40:
        lists[count]=400
    elif lists[count]==60:
        lists[count]=600
    elif lists[count]==80:
        lists[count]=800
    
print(lists)'''

'''listss=[10,20,30,40,50,60,70,80,90,100]
listssr=[]
count=len(listss)-1
while count>=0:
    listssr.append(listss[count])
    count-=1
print(listssr)'''

#Finding odd and even in list:-
'''list1=[1,2,3,4,5,6,7,8]
odd=[]
even=[]
for i in list1:
    if i%2==1:
        odd.append(i)
    else:
        even.append(i)
print("Odd",odd)
print("Even",even)'''

#Sets:-
'''num={10,20,30,40,50}
print(num)

for i in num:
    print(i)

num.add(60)
print(num)

num.remove(50)
print(num)

num.pop()
print(num)'''

#dictionary:-
'''std=input("enter the name:")
if std=="jagan":
    jagan={"rollno":3,"mark":78,"place":"vellore"}
    print(jagan)
elif std=="kali":
    kali={"rollno":4,"mark":80,"place":"Pudukkottai"}
    print(kali)
elif std=="arun":
    arun={"rollno":5,"mark":85,"place":"chennai"}
    print(arun)
elif std=="ganash":
    ganash={"rollno":6,"mark":78,"place":"Karkudi"}
    print(ganash)
elif std=="lokash":
    lokash={"rollno":3,"mark":78,"place":"T.malai"}
    lokash.keys("place"
    print(lokash)
else:
    print("student name not found")'''

list1=["green","blue","red","red","green","green","blue","green"]
'''green=[]
for i in list1:
    if i=="green":
        green.append(i)
print(len(green))
print(green)
set1=set(list1)
print(set1)'''


'''list1=["green","blue","red","red","green","green","blue","green"]
un=[]
for i in list1:
    if i not in un:
        un.append(i)
print(un)'''


'''count=0
for i in range(1,31):
    if i%3==0:
        count+=1
print(count)'''


'''num=[1,2,0,0,0,3,4,5,6]
even=0
odd=0
for i in num:
    if i%2==0:
        even+=1
    else:
        odd+=1
print("even:",even)
print("odd",odd)'''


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

'''count=0
add=0
for i in range(1,10+1):
    user=int(input("enter the value 1 to 10:"))
    if user==3:
        count+=1
print(count)'''

#Two in list into set:-
'''keys=["jagan","arun","kali"]
place=["vellore","chennai","pudhukkota"]
value={}
count=0
while count<(len(keys)):
    value[keys[count]]=place[count]
    count+=1
print(value)'''

#d={'name': 'santhosh', 'position': 'python', 'salary': '12LPA', 'age': '21'} remove name
'''d={'name': 'santhosh', 'position': 'python', 'salary': '12LPA', 'age': '21'}        
r={}
for i in d.keys():
    if i!="name":
        r[i]=d[i]
print(r)'''


'''a=[1,2,3, 4, 10]
b=[4,5,6, 10, 4]
result=[]
for i in a:
    result.append(i)
for i in b:
    result.append(i)
print(result )

result2=[]
for i in a:
    for j in b:
        if i == j:
            if i not in result2:
                result2.append(i)
print( result2 )'''

num=[1,2,3,4,5]
num
user=int(input("no:"))
for i in num:
        num1.append(i)
        
print(num1)

        

        






