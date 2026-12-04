# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 15:40:48 2026

@author: sri4s
"""

############  if statement examples
##### VOTING ELIGIBILITY
## If person's is >=18 display : eligible to vote
## else : not eligiblr to vote
age = int(input("Enter the age of voter"))
if age >= 18:
    print("eligible to vote")
else:
    print("not eligible to vote")

#### CHECK IF THE DELIVIRY IS FREE 
# TOTAL AMOUNT >200 DELIVERY FREE
# ELSE: DELIVRY FEE IS 30
amount = float(input("enter the total bill"))
if amount > 200:
    print("DELIVERY IS FREE")
    print("total bill : ", amount)
else:
    print(" 30rs delivery is added")
    print("total bill :", amount+30)


### IF - ELIF -- ELSE##
## CHECK IF THE NUMBER IS = +VE OR ZERO OR -VE

num = int(input())
if num ==0:
    print("zero")
elif num > 0:
    print("+ve")
else:
    print("-ve")



### MARKS FOR THE GRADE COMMISION
m =int(input())
if m>=80:
    print("gradeA")
elif  m>=65:
    print("GRade B")
elif m>= 55:
    
    print("Grade C")
else:
    print("failed")
































