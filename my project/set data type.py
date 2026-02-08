'''s={1,2,3,4,5,6,7}
print(s)'''

'''s=set()
n=int(input("enter the elements:"))
for i in range(n):
  x=int(input())    add the elemrnts in the set
   s.add(x)
print(s)'''

'''lst=[i for i in range(1,7)]
print(lst)'''

'''list=[]
n=int(input("enter the number elements:"))
for i in range(n):
    x=int(input())
    list.append(x)
print(list)'''

'''s={10,20,30,40}
s.remove(10)
s.discard(20)
print(s)'''


'''s={5,20,25}
x=int(input("enter the element:"))
if x  in s:
    print("element is found")
else:
    print("element is not found")'''

'''s={2,4,6,8}
print(len(s))'''

'''s={2,3,4,5,7}
count=0
for i in s:
         count+=1
print(count)'''


'''s={1,2,3,4,6,8}
b={3,5,67,8,9}
print(s|b)'''


'''s={1,2,3}
b={2,3,4}
print(s&b)'''

'''s={1,2,3}
b={2,4}
print(s-b)'''

'''s={1,2,3}
b={3,4,6}
print(s^b)'''

'''s=input("enter the string:")
vowels={'a','e','i','o','u'}
result=set()
for ch in s:
     if ch in vowels:
        result.add(ch)
print(result)'''

'''s={1,2,3,4,5,6,7,8}
result=set()
for i in s:
    if i%2==0:
        result.add(i)
print(result)'''

'''s={1,2,3}
a={3,2,1}
if s==a:
    print("sets are equal")
else:
    print("sets are not equal")'''

'''a={1,2}
b={1,2,3,4}
print(a.issubset(b))
print(b.issuperset(a))'''

'''a={1,2,3}
b={4,5,6}
if a.isdisjoint(b):
    print("disjoint sets")
else:
    print("it is not a disjoint sets")'''

'''a={10,20,30}
s=a.copy()
print(s)'''

'''s={1,2,3,4}
b=s.clear()
print(b)'''

s=input("enter tge string:")
print(len(set(s)))




