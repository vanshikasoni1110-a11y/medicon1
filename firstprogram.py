# print("hello world.","vanshika ")
# print(3) 
# print(23+3)
# name ="vanshika"
# age = 23
# age2 = age
# print ("my name is :" ,  name)
# print ("my age is : " , age)
# print (age2)
# print(type(name),type(age))
# print('hello')
# print('world')
# print("hello"+"world")
'''age = 20
old = False
a = None
print(type(age))
print(type(old))
print(type(a))
print(age,old,a)'''
'''a = 3
b = 4
sum = a+b
sub = a-b
mul = a*b
div = a/b
print(sum,sub,mul,div)
print(type(sum),type(mul),type(sub),type(div))'''

#arithmetic opertors
'''a = 10
b = 3
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)#remainder
print(a**b)#a^b
'''
#relation operators
''' a=30
# b=50
# print(a==b)#false
# print(a<b)#true
# print(a!=b)#true
# print(a>b)#false
# print(a<=b)
# print(a>=b)
'''
#assigment opertors
'''num = 3
num += 3
print("num : ",num)
# num -= 3
# print("num : ",num)
# num *= 3
# print("num : ",num)
# num /= 3
# print("num : ",num)
# num %= 3
# print("num :",num)
# num **= 3
# print("num :",num)
'''
#logical operators
'''a = 8                                
b = 5
print(not False)
print(not(a<b))
age = 20
has_id = True
if age >= 18 and has_id:
    print("You can enter")'''

'''value = True #it says that both the values is says true
value1 = True
print("and opertors:",value and value1)
print("or opertors:",value or value1)'''#'''#in or conditon agr ek bhiii true huaa too ans true ayegaa
#type conversion
'''a = 6.57
a = str(a)
print(a)
print(type(a))'''
#input function
'''name = input("enter your name:")
print("hellooo", name)
age = input("enter your age:")
print("your age is perform at your personality", age)'''
#float(input("enter your age20"))
'''name = input("enter your name:")
age = input("enter your age:")
marks = input("enter your marks:")
print("beutiful",name)
print("nice ",age)
print("excellent",marks)'''
#sum of two numbers
'''val1 = 2
val2 = 4
sum = val1 + val2
print(sum)'''
#user input sum of two numbers
"""num1 = int(input("enter first number:"))
num2 = int(input("enter second number:"))
sum =  num1 + num2
print("sum is = ",sum)
print(type(num1),type(num2))"""
#input square of a area
"""val = int(input("enter a number:"))
val_square = val * val
print("square of a number is :",val_square)
val_square = val*4
print("perimeter of a square is :",val_square)"""
#area of circle
"""val =float(input("enter the radius:"))
val_area = 3.14*val*val
print("area of circle is:",val_area)
val_circumference = 2*3.14*val
print("circumfrence of circle is :",val_circumference)"""
#2float inputs and avr
'''val1= float(input("enter the first number:"))
val2 = float(input("enter the second number:"))
sum = val1+val2
print("sum is :",sum)
avr = sum/2
print("average is :",avr)'''
#input 2 no and this will grteater no say true or false
"""a = int(input("enter the first number:"))
b = int(input("enter the second number:"))
print("if a is greater than b:",a>=b)"""

#string functions(class2)

'''str = "Vanshika soni.\ti am a good girl "
len1 =len(str)
print(len1)
str1 = " i love python programming so muchh"
len2 = len(str1)
print(len2)
final_len = len1+len2
print(final_len)'''

"indexing"
# str = "vansh"
# ch = str[4]
# print(ch)
"slicing"
# str  = "vansh"
# print(str[0:len(str)])
# str = "vanshika"
# print(str[1:7])
# "negative index"
# str = "vansh"
# print(str[-5:-1])
# str = "i am studying in sage university"
# str = str.capitalize()
# print(str)
# print(str.replace("i","a"))
# print(str.find("a"))
# print(str.count("am"))
"input form user and find length"
# name = input("enter your name:")
# length = len(name)
# print(len(name))
"find a occurrence of '$'"
# str = input("enter the string:")
# str = str.count('$')
# print(str)
"conditional statements if - elif - else"
"if(con) = true"
"elif(con) = agr 1 statment right naa hoto isee check kree"
# age = 20
# if(age >= 18):
    #  print("you are eligible for voting")
    #  print("you can drive")
# light = "white"
# if(light=="red"):
#     print("stop")
# elif(light=="green"):
#     print("go")
# elif(light=="yellow"):
#     print("get ready to goo")
# else:
#     print("no colour found")

# age = 24
# if(age>=18):
#     print( " you can vote")
# else:
#     print("you can not vote")

"grade program"
# marks = int (input("enter your marks:"))
# if(marks>=90):
#     print("A")
# elif(marks>=80 and marks<90):
#     print("B")
# elif(marks>=70 and marks<80):
#     print("C")
# else:
#     print("D")

"nesting if kee andr if"

# age = int(input("enter your age:"))
# if(age>=18):
#         if(age>=80):
#             print("cannot drive")
#         else:
#             print("you can drive")
# else:
#         print("you can not drive")


"even and odd program"
# num = int(input("enter your number:"))
# if(num%2==0):
#     print("even number") 
# else:
#     print("odd number")

"""three no find greater"""
# a = int(input("enter the first number:"))
# b = int(input("enter the second number:"))
# c = int(input("enter the third number:"))
# if(a>=b and a>=c):
#     print("first is greater")
# elif(b>=c):
#     print("second is greater")
# else:
#     print("third is greater")

"4 vala krnaa hee greater no find krne ke liye" 
# a = int (input("enter the first number:"))
# b = int(input("enter the second number:"))
# c = int(input("enter the third number:"))
# d = int(input("enter the fourth number:"))
# greater = a
# if(b>greater):
#     greater = b
#     if(c>greater):
#         greater = c
#         if(d>greater):
#             greater = d
#             print("greater is :",greater)

"program to cheak multiple of 7"
'''num =int(input("enter the no:"))
if(num%7==0):
    print("multiple of 7")
else:
    print("not the multiple of 7")'''
# palindrome program
'''num = (input("enter a number:"))
if num == num[::-1]:
    print("palindrome")
else:
    print("not palindrome")'''

'''text  = input("enter a string:")
if text == text[::-1]:
    print("palindrome")
else:
    print("not palindrome")'''
'''num = int(input("enter a number"))
if num %2 == 0:
    print("its even")
else:
    print("odd")''' 
number = [1,4,4,8,9]
print("largest number is :", max(number))
print("smallest number is :",min(number))














