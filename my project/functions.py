#def greet():
   #print("hello,welcome")
#greet()              #basic function program

#def ass(a,b):
    #print(a+b)
#ass(10,20)       #with arguments and formal parameters

#def square(n):
    #b=n*n
    #print(b)    #square of the given number
#square(5)

#def aritemetic(a,b):
   # print(a+b,a-b,a*b)
#aritemeic(10,5)           #arithemetic operators

#def greet(name="user"):
   #print("hello",name)     #default argument
#greet()
#greet("ramya")

#def student(name,age):
    #print(name,age)         #keyword arguments
#student(age=20,name="sita")

#def even_odd(n):
    #if n%2==0:
       # print(n)
    #else:
        #print("it is a odd number")
 
#even_odd(6)          #even_or odd

#def factorial(n):
    #fact=1
    #for i in range(1,n+1):
        #fact=fact*i
    #print(fact)
#factorial(5)

#def reverse(n):
    #rev=0
    #while n>0:
        #d=n%10
        #rev=rev*10+d    #reverse of the number
        #n=n//10
    #print(rev)
#reverse(123)

def palindrom(n):
    rev=temp
    sum=0
    while n >0:
        d=n%10
        sum=sum*10+d
        n=n//10
    return rev==temp
num=121
if palindrom(num):
    print("it is palindrome")
else:
    print("it is not a palindrome")


        

