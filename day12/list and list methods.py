# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 09:55:39 2026

@author: sri4s
"""

#### VALIDATE A PAN NUMBER

pan = input()
if len(pan) == 10:
    if pan[:5].isupper() and pan[5:9].isdigit() and pan[-1].isupper():
        print("enter VALID PAN number")
else:
    print("Inavlid PAN number ")
    
pan = input().upper()
if len(pan) == 10:
    if pan[:5].isalpha() and pan[5:9].isdigit() and pan[-1].isalpha():
        print("enter VALID PAN number")
else:
    print("Inavlid PAN number ") 
    
    

## list  and list method

l = [1, 2, 3, 1, 2, "hello", 10.25]
print(l[-6:3])
print(l[4:-1:-1])
print(l[10::-1])


## list charcterstics
# ordered collection
l =[1, 2, 3, 1, 2, "hello", 10.25]
print(l)

## accesing list elements by index
l = [1, 2, 3, 1, 2, "hello", 10.25]
print(l[0])
print(l[-1])
print(l[6])
print(l[10])


### slicing
l = [1, 2, 3, 1, 2, "hello", 10.25]
print(l[-6:-3])
print(l[4:-1:-1])
print(l[10: : -1])
print(l[-100 :])

## list operations
# 1. list concatination
#  2. list repetation
l1 = [1, 2, 3, 4]
l2 = [4, 5, 6]
print(l1+l2)
print(l2 +l1)

l3 = [1, 2, 3]
print(l3*3)
print([0]*10)

###### nested list
l = [1, 2, 3, [4, 5, 6, [10, 20, 30], 7], 3.5]
print(l[0])
print(l[3])
print(l[3][1])
print(l[3][3][1])
















