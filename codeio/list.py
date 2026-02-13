#List:-
#["Hii",18,03,2002]
'''list1=["Hii",18,3,2002]
print(list1[2])'''

#[1,2,3,4,5,6] and [1,2,3,1,2,3,1,2,3,1,2,3,1,2,3]
'''list1=[1,2,3]
list2=[4,5,6]
list3=list1+list2
list4=list1*5
print("list 3 :",list3)
print("list 4 :",list4)'''

#List Methods:-
# 9
'''list1=[1,2,3]
list2=list1*3
print(len(list2))''' # used to find length  of List.

#[1,2,3,4]
'''list1=[1,2,3]
list1.append(4) #used to add "ONE" element  in last place.
print(list1)'''

#[1,2,3,4,5,6]
'''list1=[1,2,3]
list2=[4,5,6]
list1.extend(list2) #used to add "MORE" element  in last place.
print(list1)'''

#[0,1,2,3]
'''list1=[1,2,3]
list1.insert(0,0) #used to insert value were you want by index.
print(list1)'''

#empty[ ]
'''list1=[1,2,3,4,5]
list1.clear() #used to delete all element.
print(list1)'''

#count value: 3
'''list1=[1,2,2,3,3,3,4,4,4,4]
print(list1.count(3)) #used to count the values.
print(min(list1)) #used to find small value.
print(max(list1))''' #used to find large value.

#Nested list:-
'''lists=[[1,2,3,4],[4,5,6]]
print(lists[0][0:3:2])'''


#---------------Tuples---------------->

'''num=(1,2,3,4,5)
print("before",num)
num+=(6,)
print("after",num)'''

#Traversal:-
'''fruits=("apple","banana","mango","kiwi","strawberry")
for i in range(len(fruits)):
    print(fruits[i])'''

#Slicing:-
'''fruits=("apple","banana","mango","kiwi","strawberry")
print(fruits[0:5:2])'''

'''num=[2,5,1,8,4]
print(num[1:4])
num[2:4]=[3,7]
print(num)'''

#Dictionary:-
'''map={1:"one,123",2:"two,456"}
print(map)
print(type(map)) #<class 'dict'>
print(map[1])# or print(map.get(1)) output : one,123

#keys
print(map.keys()) #keys([1, 2])

#values:-
print(map.values()) #values(['one,123', 'two,456'])

#items:-
print(map.items()) #items([(1, 'one,123'), (2, 'two,456')])

#insert
map[3]="three"
print(map) #{1: 'one,123', 2: 'two,456', 3: 'three'}'''

#Set:-
'''set1={1,2,3,1,2,3}
print(set1)  #{1, 2, 3}
print(type(set1)) #<class 'set'>

set1.add(4)
print(set1) #{1, 2, 3, 4}

set1.remove(4)
print(set1) #{1, 2, 3}

list1=[4,5,6]
set2=set(list1)
print(set2) #{4, 5, 6}'''

#Set Operations:-
'''set1={1,3,4}
set2={1,4,5}

#Union
print(set1.union(set2)) #{1, 3, 4, 5}

print(set1.intersection(set2)) #{1, 4}

print(set1.difference(set2)) # {3}

for i in set1:
    print(i) # 1 3 4

print(1 in set2) # True'''

#task:-
'''set1={1,2,3,4}
set2={4,5}
set3={2,3,4,5,7,8}
print(set1.union(set2).intersection(set3)) #{2, 3, 4, 5}'''

#List Comprehension:-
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
# or
'''list1=[1,2,3,4,5,6,7,8]
odd=[i for i in list1 if i%2==1]
even=[i for i in list1 if i%2==0]
print(odd)
print(even)'''
















