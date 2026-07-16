# print("Good morning Mohd uzair ")
##print mohd uzair gour
# """hey
# mohd uzair
# how are you
# what are your doing """
# veriable
# c= "uzair"
# b=3j
# a=1.2
# d=-1
# e=True
# f= False
# print(type(d))
# print(type(a))
# print(type(c))
# print(type(b))
# print(type(e))
# print(type(f))
# print((f,e))
# string indexing
# a= "uzair "
# print(a[-2])
# see uni code any character
# a="A"
# print(ord(a))
# chr to uni code
# print(chr(65))
# string slice
# a="mohd uzair "
# print(a[0:5:1])
# print(a[1:3])
# data type convertion explicit converstion
# a=12
# print(type(a) ,(a))
# a=str(a)
# print(type(a),(a))
# print(bool(a))
# a=0
# print(bool(a))
# implicit converstion
# a=12
# print( 12/3 )
# print(type(12/3))
# input or output
# pg for accept phone number of user
# phone=input("ENTER YOUR PHONE NUMBER")
# print(f"for confermetion your phone number is {phone }")
# pg  for user age
# age=input("Enter your age ")
# print(f"Your are {age} year old")
# arthmetic opertion
# a=5
# b=20
# print(f"add{a+b}sub{b-a}mul{a*b}div{b/a}floor div{b//a} modulus{b%a} exp or power{20**5}")
# compuond assingment opretors
# a=20
# a= a+60
# a=a+20
# b=20
# b= b-10
# b=b-10
# print(f"value of a is after compund assin{a}")
# print(type (a))
# comparison operation
# a=12.12
# b=12
# print(a==b)
# print(a!=b)
# print(a>=b)
# print(a<=b)
# trival questions
# print(124<136)
# print(145>134 or 45==56 !=135==234 or 11==11)
# print( True and bool(0))
# conditional satement
# a=10
# if a<6:
#     print("i will do task A")
# else:
#     print("i will do task B")
# if else condition
# money=int(input("hey mom please provide me money for my phone"))
# if money>=120000:
#     print(" i have an iphone")
# else:
#     print(" i have an android")
# accept two number  print the greatest num
# num1=float(input("enter first number"))
# num2=float(input("enter second number "))
# if num1>num2:
#     print("fisrt num is grt",num1)
# else:
#     print("second num is grt",num2)
# gender=bool(input("enter your gender m/f"))
# if gender=="m":
#     print("good morning sir")
# elif gender=="f":
#     print("good morning mam")
# else:
#     print("invalid value")
# odd even numbefr
# num=float (input("Enter your number"))
# if num%2==0:
#     print("it is an even number")
# elif num%2!=0:
#     print("it is an odd number")
# else:
#     print("enter valid number ")
# check valid age for vote
# age=int(input("Enter your age "))
# if age<=17:
#      print(" you are not elgible to vote")
# elif age>=18:
#      print("you are eligble to vote ")
# else:
#      print(" enter valid value")
# year=int(input("enter the year"))
# if (year%4==0 and year%100!=0)or(year%400==0):
#                print("it an leap year")
# else:
#      print("its an  not leap year")
# loops for loop
# create table
# n=int(input("Enter number which  table you want"))
# for n in range(n,(n*10)+1,n):
#      print(n)
#  loops on string using index values
# a="mohd uzair"
# print(len(a))
# for i in range(len(a)):
#      print(a[i])
# loops on string using iterate directly on string only access to the character  instead index values
# a="mohd uzair"
# for i in a:
#      print(i)
# loops for break and continue else statement
# for i in range(1,15):
#       if i==12:
#             break
#       print(i)
# for i in range(1,15):
#       if i==12:
#             continue
#       print(i)
# for i in range(1,15):
#       if i==13:
#             print(" break stement is exicuted ")
#             break
#       print(i)
# else:
#       print("break statement is not exicuted")
# while loop
# a=0
# while a<10:
#      a+=1
#      print(a)
# user define function
# def uzair():
#      print("Good morning")

# uzair()
# create function for sum of the numbers positional argument
# def sum(a,b):
#      print(f"the sum of the number is {a + b}")
# sum(12,45)
# create defualt argument function
# def introduction(name,age):
#      print (f"hey  i am {name} and i am {age} year old ")

# introduction(name="MOHD UZAIR",age=20)
# create def keyword argument function
# def greet(name="guest"):
#      print(f"hey {name}")
# greet("uzair")
# use of return function
# def hello():
#      return "hello  mohd uzair"
# print(hello())
# list [] change values after creation
# number=[1,4,5,3]
# number[2]=10
# number[0]=20
# print(number)
# loops on list
# num=[1,5,6,3,7,9]
# for i in range(len(num)):
#      print(num[2:7])
# some methods od list
# .append
# number=[1,4,26,3]
# number.append(5)
# print(number)
# .insert
# number = [1, 4, 26, 3]
# number.insert(2,10)
# print(number)
# .extend
# number = [1, 4, 26, 3]
# number.extend([20,32,40])
# print(number)
# .remove
# number = [1, 4, 26,4, 3]
# number.remove(4)
# print(number)
# .pop_item
# number = [1, 4, 26, 3]
# popped_item=number.pop(3)
# print(number)
# .index find index values by element
# number = [1, 4, 26, 3]
# number=number.index(26)
# print(number)
# number = [1, 2,6,6,6, 26, 3]
# number=number.count(6)
# print(number)
# number.sort
# number = [1, 4, 26, 3]
# for i in range(len(number)):
#      number.sort()
# print(f"{number}")
# reverse a list order
# number = [1, 4, 26, 3]
# number.reverse()
# print(number)
# taple in pythone
# a=(1,2,3,4)
# print(type(a))
# a=(12,"heloo",45)
# print(type(a))
# 2 method of taple
# a=(12,45,67,34,2 ,2 ,2, 4,2)
# index=a.index(45)
# count=a.count(2)
# print(f"{index},{count}")
# syntex of dictionary
# d={1:"hello", 2:56}
# for i in range(1 ,3):
#      print(d[i])
# change in values after creation
# a={"num":100,2:200,3:3000}
# a[1]=1000
# a["num"]=2000
# a.update({2:600}) #update value
# a[4]=400 # create key and value
# del a[3] #delete key
# print(a)
# travesing on dictionary
# a={10:200,2:300,3:400 , "name":"mohd uzar"}
# for i in a:
#      print(a[i])
# a={10:200,2:300,3:400 , "name":"mohd uzar"}
# for i in a.values():
#      # print(i)
# deepcopy
# a = {1: 100, 2: 200, 3: 3000}
# b=a
# b[1]=200
# print(a)
#  shellcopy .cpoy()
# a={1:100,2:200,3:3000}
# b=a.copy()
# b[1]=200
# print(a)
# .get()
# a = {1: 100, 2: 200, 3: 3000}
# b=a.get(2)
# print(b)
# .item()
# a = {1: 100, 2: 200, 3: 3000 ,"h":"hello"}
# b=a.items()
# print(b)
# .pop()
# a = {1: 100, 2: 200, 3: 3000}
# b=a.pop(3)
# print(b)
# .pop item()
# a = {1: 100, 2: 200, 3: 3000}
# a.popitem()
# print(a)


# execption handling or errors
# syntex error
# print("hello"
# IndentationError
# def funv():
#      print("hello")
# print ("hello ") if a=0:
#  exceptional handling key words
# a=int(input("Enter your number"))
# try:
#      print(10/a)
# except Exception as err:
#      print(f"number can not divied by zero {err}")
# else:
#      print("No error occured")
# finally:
#      print("i am done division")

# raise exeception error by self
# age=int(input("enter your age"))
# try:
#      if age<10 or age>18:
#           raise ValueError("your  age must be b/w 10 and 18")

#      else:
#           print("welcome to clube")
# except Exception as arr:
#      print(f"an error occured as {arr}")
# print("clube will be starte soon :-")


# file Handling

# open a file
# p=open('hello.py')
# print(p.read())

# create new file  with mode 'w'
# p=open("mohduzair.txt",'w')
# p.write("now  i am ")
# p.close()
# usin 'a' mode for append or create new
# p=open("mohduzair.txt",'a')
# p.write("now  i am good  ")
# p.close()

# create file with 'x' mode
# p=open("x.text"),x

#opps 
#classs in oops

# class uzair:
#     a=12 #attributes
#     def hello(self):
#         print("hey i am uzair") #method

#     print("hey i jgugam mohd uzair i am getting initialized")    
# print(uzair().a)
# uzair().hello()
# #object blue print of a class

# object=uzair()

# create a class and its ojects and some denderfunction and function this an proper syntex of class 
# class Factory:
#     def __init__(self,material,zips,pockets):
#         self.material=material
#         self.zips=zips
#         self.pockets=pockets

#     def show(self):
#         print(f"your object details are {self.material},{self.zips},{self.pockets}")    
              
# adidas=Factory("lether",3,2)
# campus=Factory("nylon",6,3)

# campus.show()
# adidas.show()

# instance atttribute and function 
# class name:
#     def __init__(self,uzair):#instance attributes
#         self.uzair=uzair         
#     def show(self):
#         print(f"your name is {self.uzair}")
# oj=name("abuzr")
# oj.show()
# class method
# class myclass:
#     @classmethod
#     def show(cls):
#         a="mohd uzair"
#         print(f"this is a class fuction {a}")

# obj=myclass.show()
# #staticmethod
# class myclass:
#     @staticmethod
#     def satic_method():
#         print("this is a static method ")
# obj=myclass.satic_method()

# 4 pillars
# (1) is inheritance (class attributes and methods)
# class Factorymumbai:
#     a="i am a class Attribute in mentionde in factorymumbai"
#     def hello(self):
#         print("hello  i am a class method  in mentioned factorymumai")

# class Factorypune(Factorymumbai):
#     pass        
# obj=Factorymumbai()
# obj2=Factorypune()
# print(obj2.a)
# obj2.hello()

# inheritance with is instance 
# class intro:
#     def __init__(self,name):
#         self.name=name
#     def hello(self):
#       print(f"my name is {self.name}")   
# class name2(intro):
#    pass  

# obj=intro("mohd uzair")
# obj.hello()
# obj2=name2("abuzr")
# obj2.hello()
# class parent:
#     def __init__(self,name):
#         self.name=name
       
# class child(parent):
#     def display(self):
#         print(f"my name  is {self.name}")
#         pass

# obj=child("mohd uzair")  
# obj1=parent("mohd abuzr")      
# print(obj1.name)
# print(obj.display()
# class method 
# class students:
#     college="abc"
#     def __init__(self,name):
#         self.name=name
#     def show(self):
#         print("name",self.name)
#     @classmethod
#     def hello(cls):
#         print("collg",cls.college)
# s1=students("uzair")
# s1.show()
# students.hello()    
# class Information:
#     Name="mohd uzair"
#     def __init__(self,phone):
#         self.phone=phone
        
        
#     def show(self):
#         print(f"your phone number is: {self.phone}")
#     @classmethod
#     def name(cls):
#         print(f"your name is :", cls.Name)
# info=Information(6398450036)
# info.show()
# Information.name()

# class inheritance
# class Human:
#     def __init__(self,name):
#         self.name=name
#     def show(self):
#         print(f"your name is : {self.name}")    

# class Animal(Human):
#     pass

# obj=Human("uzair")
# obj2=Animal("lion")
# obj.show()
# obj2.show()
#  create class paresnt class and child class more perameters  using super fuctions 
 
# class Animals:
#     def __init__(self,name):
#         self.name=name
#     def show(self):
#         print(f"i am  {self.name}")
# class Human(Animals):
#     def __init__(self, name, age):
#         super().__init__(name)
#         self.age=age 
#     def show(self):
#         print(f"my name is {self.name} and  i am {self.age}  year old")  

# obj=Animals("DOG")  
# obj1=Human("Mohd uzair",19)   
# obj.show()
# obj1.show()   

# mutliple class inheritance
# class Animalas:
#     name1="lions"
#     pass
# class humans:
#     name2="MOhd uzair"
#     pass
# class robots(Animalas,humans):
#     name3="chr1233"
    
# obj=robots()
# print(obj.name1)

# multiple inheritance construction took only one class
# class Animalas:
#     def __init__(self,name):
#         self.name=name
#     def show1(self):
#         print(f"my name is {self.name}")    
    
# class humans:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age 
#     def show2(self):
#         print(f"my name is {self.name} i am {self.age} year old")           
# class robots(humans,Animalas):
#     pass

# obj=robots("mohd uzair",19)
# obj.show2()


#multiple inheritance in class
# class Factory:
#     def __init__(self ,material,zip):
#         self.material=material
#         self.zip=zip
# class Factbhopal(Factory):
#     def __init__(self, material, zip,color):
#         super().__init__(material, zip)
#         self.color=color
    
# class pune(Factbhopal,Factory):
#     def __init__(self, material, zip, color,pocket):
#         super().__init__(material, zip, color)
#         self.pocket=pocket
#     def show(self):
       
#         print(f"{self.material},{self.zip},{self.color},{self.pocket}")

# obj=pune("lether",3,"red",6)
# obj.show()

# polymophism method over loading 
# class Calculator:
#     def add(self,a,b):
#         return a+b
#     def add(self,a,b,c):
#         return a+b+c
    
# obj=Calculator()

# print(obj.add(10,20,30))
# class Cal:
#     def add(self,*args):
#         return sum(args)
# obj=Cal()
# print(obj.add(10,20))
# method overrinding
# class Human:
#     def show(self):
#         print("i am human")
# class Animal(Human):
#     def show(self):
#         print("i am animal")
# obj=Animal()
# obj.show()                                                                

# Duck typing 
# class Animal:
#     def show(self):
#         print(" i am animal")
# class Human:
#     def show(self):
#         print(" i am human ")
# obj=Human()
# obj2=Animal()
# obj.show()
# obj2.show()

#  encapculation i n pythone 3 types public protected and private
# public
# class Animal:
#     a="dog"
  
#     def show(self):
#         print(" i am animal")
# class Human(Animal):
#     def show2(self):
#         print(" i am human ")
# obj=Human()
# print(obj.show())

# proctected
# class Animal:
    # _a="dog" # protected attribute
  
#     def _show(self): #proctected metod 
#         print(" i am animal")
# class Human(Animal):
#     def show2(self):
#         print(" i am human ")
# obj=Human()
# print(obj._show())

# private 

# class Demo:
#     def __init__(self,name,_age,__salary):
#         self.name=name
#         self._age=_age
#         self.__salary=__salary
# class dm(Demo):
#     def show(self):
#         print("inside the Demo:")
#         print(f"{self.name}")
#         print(f"{self._age}")
#         print(f"{self.__salary}") 

# obj=dm("mohd uzair",19,50000)
# print(obj.__salary)

# abstraction in pythone

# from abc import ABC ,abstractmethod
# class abstrart(ABC):
#     @abstractmethod
#     def area(self):
#         pass
#     @abstractmethod
#     def premeters(self):
#         pass
# class circule(abstrart):
#     def __init__(self,radius):
#         self.radius=radius
#     def area(self):

#         print(" i am also done")
#     def premeters(self):

#         print( "i am done")
#     def show(self):

#         print(f"{self.radius}")
# class squre(abstrart):
#     def __init__(self, side):
#         self.side=side
#     def show(self):
#         print(f"{self.side}") 
#     def area(self):
#         print(" i am also done")
#     def premeters(self):
#         print( "i am done")  
# obj=circule(7)
# obj.show()
# obj2=squre(30)
# obj2.show()

# from abc import ABC , abstractmethod
# class Animal:
#     @abstractmethod
#     def make_sound(self):
#         pass
# class Dog(Animal):
#     def make_sound(self):
#         print("Dogs says woof")
# class Cat(Animal):
#     def make_sound(self):
#         print("Cat saya meaow")
# obj=Dog()
# obj.make_sound()
#  dunder method 
# class Calculator:
#     def __init__(self, name,a):
#         self.a=a
#         self.name=name
#     def __str__(self):
#         return f"you are {self.name}"
#     def __add__(self, other):
#         return f"your sum is {self.a + other.a}"
    
# obj=Calculator("add",30)
# obj2=Calculator("add",20)
# print(obj.a)

# class Students:
#     def __str__(self):
#         return "student intance"

# s=Students()
# print(s)   
               
# class Students:
#     def __repr__(self):
#         return "Students()"
# check length of object
# class Students:
#     def __len__(self):
#         return 5
# s=Students()
# print(len(s))
# comparison dandar methods
# class Students:
#     def __init__(self,value):
#         self.value=value
#     def __gt__(self, other):
#         return self.value < other.value
                         
# obj=Students(30)                         
# obj1=Students(31)
# print(obj < obj1)
# call object like function 
# class Demo:
#     def __call__(self):
#         print("object called")
# c=Demo()
# c()        


# decorator 
# def my_decorator(func):
#     def warrper():
#         print("something before run the function :")
#         func()
#         print("somting After run the function :")   
#     return warrper
# @my_decorator
# def Hello():
#     print("Hello!")

# Hello()

# Decorator with arrguments

# def my_dacorator(func):
#     def warrpar(a,b):
#          print("something before run the function :")
#          func(a,b)
#          print("thankyou hope you like it  :")
#     return warrpar
# @my_dacorator
# def addition(a,b):
#     print(f"your sum is :{a + b}")

# addition(10,20)

#  *args ** kwargs 

# def fun(*args,**kwargs):
#     print("args",args)
#     print("kwargs",kwargs)
# fun(1,2,3,name="mohd uzair",age=19)

#  addition in arges
# def adition(*args):
#     sum=0
#     for i in args:
#         sum= sum + i
      
#     print(f"Total sum is :- {sum}")
# adition(12,23,45,68,4,64,7,36,467,4,6,46,3468,47,47)

#  take information using kwarges

# def information(**kwarges):
#     print("your information is:-")
#     # information(name="mohd uzair",id=2126, phone=+916398450036)
#     for i in kwarges:
#         print(f"{i}:{kwarges[i]}")





# information(name="mohd uzair",id=2126, phone=+916398450036)

# comparihension

# l= {i:i**2 for i in range(1,10)}
# print(l)
# l=[i for i in range(1,21) if i%2!=0]
# print(l)
# l={i*i for i in range(10) if i%2==0}
# print(l)
# label=["even"if i%2==0 else "odd" for i in range(1,11)]
# print(label)

# lambda use   


# add= lambda a,b :a+b
# print(add(20,40))
# check_even=lambda x :"even" if x%2==0 else "odd"
# print(check_even(13))
# print_even=lambda a:[print(i) for i in range(1,a)  if i%2==0  ]
# print(print_even(12))
# a=lambda *args:sum(args)
# print(a(12,2,3,2,32,3,3,3,2,3,3,3,2,2))

#  map
# mapping on values
# a={1:3,4:2,5:4,64:50}
# double=list(map(lambda a: a*2,a.values()))
# print(double)
# create a new dictionay{}
# a={1:3,2:5,3:6}
# new_dl=dict(map(lambda itmes: (itmes[0],itmes[1]*2),a.items()))
# print(dict(new_dl))
# a=[12,23,34]
# n=list(map(lambda a: a*2,a))
# print(n)

# use simple function instead lambda function wtih map 
# b=(2,3,4,5,3)
# def even(x):
#     return x*2
# n=map(even,b)
# print(tuple(n))

# filter function using with simle function

# a=(1,2,4,6,3,57,86,10)
# def even(x):
#     if x%2==0:


#         return True
     
#     else :
#         False

# n=filter(even,a)
# print(tuple(n))

# fileter using lambda

# a=(1,4,6,3,67,6,5,8)
# even=filter(lambda a:True if a%2==0 else False,a)
# print(list(even))
# 
# import modules 

# for all function in module file 
# import maths
# print(maths.adition(12,23,456,776,46))

# Only for specific function 

# from maths import information

# print(information(Name="Mohd uzair",id=2126,phone=+916398456))

# import math
# print(math.sin())

# __package__ 


# from packeges import maths
# n=lambda *x:maths.adition(*x)
# print(n(10,20))


