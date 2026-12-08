# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 10:15:28 2026

@author: sri4s
"""

######## strings

### INDEXING
s = "codegnan"
print(s[0])
print(s[-1])
print(s[3])
print(s[10])

#####SLICING
s ="codegnan"
print(s[1:5])
print(s[:3])
print(s[-1:])
print(s[-1:-2])
print(s[1:6:2])
print(s[-2:-7:-1])


#### string operations

####STRING OPERARTIONS
## String cocatination
first_name = "sri"
last_name = "harsha"
full_name = first_name + " " + last_name
print(full_name)

#########STRING REPEATATION
s = "codegnan"
print(s*3)
print(s*10)

print("_" *50)

print("*" * 70)

print("0" *50)

print("0 " *50)

### check wether the string contains vowel or not

if ["a","e","i","o","u"] in s:
    print("vowel present")
