# Math= int(input("Enter the marks"))
# Science = int(input("Enter the marks"))
# if(Math and Science>=40):
#     print("pass")
# else:  
#     print("Fail")

    
# num = int(input("Enter the number"))
# if(num//3):
#     print("yes")
# else:
#     print("no")


# age = int(input("Enter the age"))
# if(age>13 and age<19):
#     print("Eligible")
# else:
#     print("Not eligible")    

# age = int((input("Enter your age")))
# if(age>=18 and age<=70):
#     print("Eligible for voting and Driving License")
# else:
#     print("You are not Eligible for voting an DL")


# def switch_Example(day):
#     return{
#         1:"Monday",
#         2:"Tuesday",
#         3:"Wednesday",
#         4:"Thursday",
#         5:"Friday",
#         6:"Saturday",
#         7:"Sunday",
#     },get(day,"Invalid day")
# print(switch_Example)


# if age>18:
#     print("Adult")
# else:
#     print("Minor")

# if age<13:
#         print("Child")
# elif child<20:
#     print("Teen")
# else:
#      print("Adult")

# num = int(input("Enter the number:"))
# if num>0:
#     print("Positive num")
#     if num % 2 == 0:
#         print("It even")
#     else:
#         print("It odd")
# else:
#     print("Not a Positive num")

# for i in range(5):
#     print(i)

# Output: 0,1,2,3,4

# count = 0 
# while count<5:
#     print(count)
#     count +=1


#     for i in range(11):
#         print(i)

# num = int(input("Enter the number: "))
# for i in range(0,11,2):
#  print(i)

# num = int(input("Enter the number: "))
# fact = 1
# i = 1
# while i<=num:
#     fact *= i
#     i +=1
#     print("factorial:", fact)

# num = int(input("Enter the number: "))
# rev = 0
# while num>0:
#     digit = num % 10
#     rev = rev*10 + digit
#     num //= 10
# print(" Reversed number :", rev)

# text = "Python"
# for words in text:
#     print(words)

# fruits= ["Apple","Banana",1,4,4.5]

# print(fruits)    ###"Apple","Banana",1,4,4.5
# print(fruits[0])  ### Apple
# print(fruits[1])   ###
# print(fruits[2])
# print(fruits[3])


# print(fruits[0:2])
  
# num=[1,2,3,4,5,6,7,8,9]
# print(num[-2:])
# print(num[:2])
# print(num[::2])


# a = num.reverse()
# print(a)

# num =[1,2,3,4,5]

# m=num.pop(0)
# print(m)
# print(len(num))

# l=[1,2,3,4,5]
# counter=0
# sum=0
# for i in l:
#     counter+=1
#     sum+=i
#     avg=sum/5
# print(sum)
# print(avg)

# fruit =["Apple","Banana","kiwi"]
# fruit.append("Grapes")
# print(fruit)
    
# fruit =["Apple","Banana","kiwi"]
# fruit.remove("Apple")
# print(fruit)

# l=[1,2,3,4,5,6,2,6]
# x=l.count(6)
# print(x)

   
# l = [1,2,3,4,5,6]
# x = 2

# if x in l:
#     print("present")
# else:
#     print("not present")

# l = [1,2,3,4,5]
# m = l.index(4)
# print(m)

# my_set = {1,2,3,4}
# print(my_set)   ###Output 1,2,3,4
# my_set = {1,2,2,4}
# print(my_set)  ###Output 1,2,4


# t1 =(1,2,3,4,5)
# print(t1[0])
# print(t1[4])

# t2 = (1,2,3,4,5,6,7,8,9,0)
# print(len(t2))

# fruit=("Apple","Banana","Orange")
# for i in fruit:
#     print(i)

# t3=(2,3,4,5,6,7)
# x = 5
# if x in t3:
#     print("Present")
# else:
#     print("Not Present")

# l1=(1,2,3,4,5,6)
# l2=(7,8,9,10,11)
# l3 =l1+l2
# print(l3)

# l4=(1,2,3,4,4,2,5)
# m = l4.count(4)
# print(m)

# t3=(1,2,3,4,5,6,7,8,9,10)
# print(t3.index(6))

# my_set={1,2,3,3,4,5}
# my_set1={1,3,3,4,5,6,8,10,34}
# print(my_set)
# int = my_set.intersection(my_set1)
# print(int)

# colour={"red","blue",'yellow','orange','white'}
# print(colour)

# n={1,2,3,4,5,6,6,3}
# print(n)

# for i in n:
#     print(i)

# n={1,2,3,4,5,6,7,8,9}
# b=n.add(10)
# print(b)

# n={1,2,3,4,5,6}
# n.remove(4)
# print(n)

# n.discard(3)
# print(n)

# n.pop()
# print(n)

# s1={1,2,3,4,5}
# s2={6,7,8,9,10}
# s3=s1.union(s2)
# print(s3)

# s4=s1.intersection(s2)
# print(s4)

# s5=s1.difference(s2)
# print(s5)

# s6=s1.copy()
# print(s6)

# print(s1.clear)

# l1=[1,2,3,4,5,5]
# t1=set(l1)
# print(t1)

# s1='WELCOME'
# x1=set(str)
# print(x1)

# l1=[1,2,3,4,5]
# l2=set(l1)
# l3=[8,4,6,78,9]
# l4=set(l3)
# l5=l2.intersection(l4)
# print(l5)

# l1=["aman","Divya","Divyam","Ashish"]
# s1=set(l1)
# l2=['chandan',"Deependra","Ashish"]
# s2=set(l2)
# s4=s1.difference(s2)
# print(s4)

# name="divyyam"
# x=set(name)
# print(x)

# s1={1,2,3,4,5}
# s2={6,7,8,9,10}
# if s1==s2:
#     print("yes")
# else:
#     print("no")

# s1={1,2,3,4,5}
# s2={6,7,5,9,10}
# s3=s1.intersection(s2)
# print(s3)

# l1=[1,2,3,4,4,5,6,6,7]
# s1=set(l1)
# print(s1)

# country={"India":"New Delhi","America":"Washintan","Egypt":"Cairo"}
# print(country)

# print(country["India"])

# country.update("Japan":"Tokyo")
# print(country)

# c1=country.update("Washintan":"New York")
# print(country.values())

# list in Dictionary

# students=[
#         {"name":"Alok","age":20}
#         {"name":"Bob","age":21}
#         {"name":"Charlie","Age":19}
# ]
# print(students[0])
# print(students[0]["name"])

# Q1
# list=[
#     {"name":"Divya","Age":21},
#     {"name":"Divyam","Age":22},
#     {"name":"kunal","Age":23}
# ]
# print(list[0]["name"])
# print(list[1]["name"])
# print(list[2]["name"])

# Q4
# list=[
#     {"name":"Divya","Age":21},
#     {"name":"Divyam","Age":22},
#     {"name":"kunal","Age":23},
#     {"name":"Priya","Age":21},
# ]
# print(list[3]["name"])

# Q5

# list_data = [
#     {"name": "Rahul", "Age": 21},
#     {"name": "Divyam", "Age": 22},
#     {"name": "kunal", "Age": 23},
#     {"name": "Priya", "Age": 21},
# ]

# for person in list_data:
#     if person["name"] == "Rahul":
#         person["Age"] = 20

# print(list_data)

# Q6

# list_data = [
#     {"name": "Rahul", "Age": 21},
#     {"name": "Divyam", "Age": 22},
#     {"name": "Neha", "Age": 23},
#     {"name": "Priya", "Age": 21},
# ]
# list_data = [person for person in list_data if person["name"] != "Neha"]
# print(list_data)

# Q7
# list_data = [
#     {"name": "Rahul", "Age": 21},
#     {"name": "Divyam", "Age": 22},
#     {"name": "Neha", "Age": 23},
#     {"name": "Priya", "Age": 21}
# ]

# oldest = max(list_data, key=lambda x: x["Age"])

# print(oldest)


# def name(parameter):
#     #code block
#     return ValueError # Optimal

# Example1
# def greet():
#     print("Hello","name")    

# greet()

# Example4
# def greet(name="Guest"):
#     print("Hello","name")

# greet("Priya") 

# Q1
# def fun():
#     print("Hello world")

# fun() 

# Q2
# def name(name):
#     print("Hello",name)
# name("Divya")

# Q3
# def num(num1,num2):
#     sum = num1+num2
#     print(sum)

# num(4,5)

# Q4
# def squ(num):
#     square=num*num
#     print(square)
# squ(6)    

# Q5
# def check(num):
#     if(num%2==0):
#         print("Even")
#     else:
#         print("Odd")
# check(7)
# Q6
# def ret(num1,num2):
#     if num1>num2:
#         print(num1)
#     elif num1<num2:
#         print(num2)
# ret(10,17)

# Q7
# def list(num1,num2,num3,num4):
#     avg=(num1+num2+num3+num4)/4
#     print(avg)
# list(1,2,3,4)

# Q8
# def vowel(string):
#     string=('a','b','c','d','e')
#     for i in string:
#         print(i)
# vowel()     

file=open("new.txt","r")
content=file.read
print(content)
file.close()


# Append Mode



