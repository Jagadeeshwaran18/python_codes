element=[10,20,30,40,50]
def add(a,b):
    c=a+b
    print("addition is",c)

class student:
    def getdetails(self):
        self.rollno=int(input("enter the roll no:"))
        self.name=input("enter the name")
        self.mark=int(input("enter the mark"))

    def printdetails(self):
        print("roll no",self.rollno,"name",self.name,"mark",self.mark)
