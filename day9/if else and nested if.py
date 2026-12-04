# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 09:46:06 2026

@author: sri4s
"""

n = int(input())

if n>=0 and n%2 ==0:
    print("number is +ve and even")
elif n>=0:
    print("the number is +ve and odd")
elif n<0 and n%2 == 0:
    print("nuber is -ve and even")
else:
    print("-ve and odd")
    
    
n = int(input("enter the number : "))

if n%3 ==0 and n%5 == 0:
    print("fizz buzz")
elif n % 5 == 0:
    print("buzz")
elif n%3 == 0 :
    print("fizz ")
else:
    print("number is not divisable by both 3 & 5")
    

## 
a = int(input())
b = int(input())
c = int(input())
if a<=b and a<=c:
    print(a, " is minimum")
elif b<=a and b<=c:
    print(b," is minimum")
else:
    print(c, ' is minimum')
    
    
###########   

n = int(input())

if n >= 0:
    if n%2 == 0:
        print("+ve and even")
    else:
        print("+ve and odd")
else:
    if n%2 == 0:
        print("-ve and even")
    else:
        print("-ve and odd")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    

