#Reverse a list
#Write a function to reverse the order of elements in a list
# INPUT:[1,2,3,4,5]
def reverList(list):
    list.reverse()
    print(list)
    return list
    

list=[1,2,3,4,5]
print(reverList(list))



#WAP to check for palindrome
#compare the list with it's reverse
def palindrome(lst):
    if lst == lst[::-1]:
        print("List is palindrome")
    else:
        print("List is not palindrome")

list=[1,2,3,2,1]
print(list)
print(list[::-1])
if list==list[::-1]:
    print("List is palindrome")
else:
    print("List is not palindrome")  





#print common element from 2 list
def common(list1,list2):
    common=[]
    for i in list1:
        if i in list2:
            common.append(i)
            
    return common

list1=[1,2,3,4,5]
list2=[6,4,2,5]
print(common(list1,list2))






#Object Oriented Programming
class Student:
    roll_no=20

    def studentData(self):
        print("Student Information")

obj=Student()
print(obj.roll_no) 
obj.studentData()      


#CONSTRUCTOR
class Demo:
    def __init__(self):            #constructor
        print("I am constructor")

    def msg(self):
        print("Hello class ")  

obj1=Demo()          
obj2=Demo()
obj1.msg()





class Hod:
    def __init__(self):#constructor
        self.name='Prashant jha' #2byte
        self.age=53 #3byte
        self.empid=1320 #1 byte
    def info(self):#instance method
        print("My name is:",self.name)
        print("My age is:",self.age)
        print("My emp id is:",self.empid)

obj=Hod()#object create
obj.info()



#parameterize constructor
class Hod:
    def __init__(self,name,age,roll_no):# parameterize constructor
        self.name=name
        self.age=age
        self.rollno=roll_no
    def info(self):#instance method
        print("Name :",self.name)
        print("Age:",self.age)
        print("Roll_No:",self.rollno)

obj=Hod('Arjun',45,101)#object create
obj.info()

#Instance Variable
#the variable create new memory for each constructor
class New:
    def __init__(self):
        self.a=13

obj1=New()
obj2=New()
obj3=New()
print(obj1.a)
print(obj2.a)
print(obj3.a)
print()
obj1.a=20
print(obj1.a)
print(obj2.a)
print(obj3.a)        





#declaring instance variable outside a class by using object
class Student:
    def __init__(self):  #constructor
        self.s_name="Gayatri" 
        self.s_roll_no=101     #declaring a instance var inside a constructor

    def getdata(self):
        self.s_mb=2020202013201202 #declaring a instance var inside a instance method
obj=Student()
obj.getdata()  
del obj.s_mb 
obj.s_branch="CE"
print(obj.__dict__)   


#Static Variable
class New:
    a=13 #Static Variable
    def __init__(self):
        self.name="Gayatri" #instance var

obj1=New()
obj2=New()
obj3=New()
print(obj1.a)
print(obj2.a)
print(obj3.a)
New.a=20
print(obj1.a)
print(obj2.a)
print(obj3.a)








# CRUD Operations
import sys

class CRUD:
    def __init__(self):
        print("Student Management System")
        self.studentID = []
        self.studentName = []
        self.studentRollNo = []
        self.studentCity = []

    def addStudent(self):
        self.studentID.append(input("Enter student ID: "))   
        self.studentRollNo.append(input("Enter student roll no: ")) 
        self.studentName.append(input("Enter student name: "))
        self.studentCity.append(input("Enter student City: "))
        print("Student Added Successfully ")

    def showStudent(self):
        if len(self.studentID) == 0:
            print("No records found ")
        else:
            print("\n------ Student Table ------")
            print("{:<15} {:<15} {:<20} {:<15}".format("ID", "Roll No", "Name", "City"))
            print("-" * 65)

            for i in range(len(self.studentID)):
                print("{:<15} {:<15} {:<20} {:<15}".format(
                    self.studentID[i],
                    self.studentRollNo[i],3
                    self.studentName[i],
                    self.studentCity[i]
                ))

    def updateStudent(self):
        sid = input("Enter Student ID to update: ")

        if sid in self.studentID:
            index = self.studentID.index(sid)

            print("\n1. ID\n2. Roll No\n3. Name\n4. City")
            choice = input("Enter what you want to update: ")

            if choice == "1":
                self.studentID[index] = input("Enter new ID: ")
            elif choice == "2":
                self.studentRollNo[index] = input("Enter new Roll No: ")
            elif choice == "3":
                self.studentName[index] = input("Enter new Name: ")
            elif choice == "4":
                self.studentCity[index] = input("Enter new City: ")
            else:
                print("Invalid choice ")
                return

            print("Student Updated Successfully ")
        else:
            print("Student ID not found ")

    def deleteStudent(self):
        sid = input("Enter Student ID to delete: ")

        if sid in self.studentID:
            confirm = input("Do you really want to delete? (yes/no): ")

            if confirm.lower() == "yes":
                index = self.studentID.index(sid)

                self.studentID.pop(index)
                self.studentRollNo.pop(index)
                self.studentName.pop(index)
                self.studentCity.pop(index)

                print("Student Deleted Successfully ")
            else:
                print("Delete Cancelled ")
        else:
            print("Student ID not found ")


# Main Menu
obj = CRUD()

while True:
    print("\n------ MENU ------")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        obj.addStudent()
    elif choice == "2":
        obj.showStudent()
    elif choice == "3":
        obj.updateStudent()
    elif choice == "4":
        obj.deleteStudent()
    elif choice == "5":
        print("Exiting program...")
        sys.exit()
    else:
        print("Invalid choice ")





#Instance Method
class Student:
    def __init__(self,name,rollno,mob):
        self.name=name #instance variable
        self.rollno=rollno
        self.mob=mob
    def display(self): #Instance method
        print(self.name," ",self.rollno," ",self.mob)

stud=Student("Prashant",100,5647354636)
stud.display()



#static method
class Student:
    #by using class name we can access static method
    @staticmethod #decorator
    def get_personal_detail(firstname,lastname):
        print("your personal details=",firstname,lastname)

    @staticmethod
    def contact_detail(mobile_no,roll_no):
        print("your contact detail=",mobile_no,roll_no)


Student.get_personal_detail("prashant","jha")
# Student.contact_detail(565647655647,1001)




# INHERITANCE in python
# Extending properrty from one class two another
# Base class:A class which inherits it's property to another is called base class or parent class
# Derived class:A class in which properties are inherited called as derived class or child class
# Types of Inheritance:1)Single Inheritance 2)Multiple Inheritance 3)Multilevel Inheritance




# SINGLE INHERITANCE
class College:            #Parent class
    def college_name(self): #member function of college
        print("Modern College")

class Student(College):     #Child Class
    def student_info(self):   #member function
        print("Name: Prashant Jha")
        print("Branch: Mechanical")
        
obj= Student()   #object create child class
obj.college_name()
obj.student_info()




#MULTILEVEL Inheitance
class College:            #first class first level
    def college_name(self): #member function of college
        print("Modern College")

class Student(College):     #second class second level
    def student_info(self):   #member function
        print("Name: Prashant Jha")
        print("Branch: Mechanical")

class Exam(Student):
    def subject(self):
        print("Subject1:Designe Engineering")    
        print("Subject2:Math") 
        print("Subject3:C-Language") 

obj=Exam()
obj.college_name()
obj.student_info()
obj.subject()                 






#MULTIPLE Inheritance
class SubMarks:   # class-1
    def __init__(self):
        self.math = int(input("Enter paper marks of math: "))
        self.DE = int(input("Enter paper marks of design engineering: "))
        self.c = int(input("Enter paper marks of c language: "))
        self.english = int(input("Enter paper marks of english: "))



class PractMarks:   # class-2
    def __init__(self):
        self.cpract = int(input("Enter practicals marks of c language: "))



class Result(SubMarks, PractMarks):   # child class
    def __init__(self):
        SubMarks.__init__(self)
        PractMarks.__init__(self)
        #print("if student pass in both subject and practical paper then pass")

    def total(self):
        if (self.math >= 40 and self.DE >= 40 and 
            self.c >= 40 and self.english >= 40 and 
            self.cpract >= 25):
            print("pass")
        else:
            print("fail")


obj = Result()
# obj.total()













#POLYMORPHISM
#means having many forms
#we can define polymorphism as the abiliyty of a message to be displayed in more than one form
#polymorphism example

class Principal:
    def role(self):
        print("Principal=I am managing all activity of college")
class Dean:
    def role(self):
        print('Dean=I am decision taking person')

class Hod:
    def role(self):
        print('Hod=I have responsibility of teachers and students')
class Faculty:
    def role(self):
        print('Faculty=I have to complete syllabus suuccessfully.')


def func(obj):#called func obj
    obj.role()#calling func
campus=[Principal(),Dean(),Hod(),Faculty()]
for obj in campus:
    func(obj) #calling function    



class Arithmetic:
    def add(self,a):
        print(a)
    def add(self,a,b):
        print(a+b)
    def add(self,a,b,c):
        print(a+b+c)

obj=Arithmetic()
obj.add(10)
obj.add(10,20)
obj.add(1,2,3)


# Handling method overloading

class Arithmetic:
    def add(self, a=None, b=None, c=None):
        if a != None and b != None and c != None:
            print(a + b + c)
        elif a != None and b != None:
            print(a + b)
        else:
            print("Enter at least two arguments")


obj = Arithmetic()
obj.add(10)
obj.add(10, 20)
obj.add(1, 2, 3)




#Constructor Overloading
#Constructor Overloading is not possible in python

class Arithmetic:
    def __init__(self):
        print("There is no argument")
    def __init__(self,a):
        print("Passing one argument")
    def __init__(self,a,b):
        print("Passing two arguments")   


obj=Arithmetic()
obj=Arithmetic(10)
obj=Arithmetic(2,2)  




#Overriding(Parent and Child relationship must be there)
class Rbi:
    def home_loan(self):
        print('Home loan=7.5')
    def car_loan(self):
        print("Car loan=8.5")

class Sbi:
    def home_loan(self):
        print("Sbi provides home loan=6.5")  
        # super().home_loan()
obj=Sbi()
obj.home_loan()#child class method override the parent class method                 



#CONSTRUCTOR overiding
class Father:
    def __init__(self):
        print("Father:i am already at brakfast table")

class Child(Father):
    def __init__(self):
        print("Child:I will be late for the breakfast")
        super().__init__()

obj=Child()
        