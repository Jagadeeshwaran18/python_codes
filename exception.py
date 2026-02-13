#Exception:-
'''a=int(input("enter a number :"))
b=int(input("enter a number :"))

try:
    c=a/b
    print("division result is",c)

    elements=[10,20,30,40,50]
    print(elements[5])
    
except ZeroDivisionError:
    print("do not divided by zero and it is 'except'")
except IndexError:
    print("index out of range")
finally:
    print("this is 'finally'")
print("thank U")'''

#---------------------------------------------------
#Threading:-
'''import time
import threading
def function1():
    count=1
    while count<=10:
        print("function: ",count)
        time.sleep(3)
        count+=1

def function2():
    count=1
    while count<=10:
        time.sleep(1)
        print("function: ",count)
        count+=1

th1=threading.Thread(target=function1, )
th2=threading.Thread(target=function2, )

th1.start()
th2.start()'''

#----------------------------------------------------
#File handling
#Its is creating and writing data:-

'''fp = open("e:\\python\\filehandling.txt", "a+")
fp.write('hello world ')
fp.close()
print('process done')'''


#Its is only reading data:-

'''fp = open("e:\\python\\filehandling.txt", "r+")
for line in fp.read(28):
    print( line )
fp.close()'''

#-----------------------------------------------
#Tkinter:-
'''import tkinter

tk=tkinter.Tk()

tk.geometry('500x400+500+100')

tk.title('USERFORM')


label1=tkinter.Label(tk, width='30', height='2', bg='brown', fg='yellow')
label1.config(text='Enter ur name')
label1.pack()

txbx1=tkinter.Text(tk, width='30', font=('arial', 20), height='2', bg='grey', fg='white')
txbx1.pack()

btn1=tkinter.Button(tk, width='30', height='2', bg='black', fg='white')
btn1.config(text='SUBMIT')
btn1.pack()


label2=tkinter.Label(tk, width='30', height='2', bg='gold', fg='black')
label2.config(text='Result is ')
label2.pack()


tk.mainloop()'''

#------------------------------------------------
#Mysql connection:-
'''import pymysql

conn1= pymysql.connect(host='localhost', database='userdb', user='root', password='admin', port=3307)

cursor1=conn1.cursor()

query="select * from userlogin;"

cursor1.execute(query)

resultset =cursor1.fetchall()


for r in resultset:
    print(r)


conn1.close()

print('ok')'''
