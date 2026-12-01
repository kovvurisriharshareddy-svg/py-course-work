# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 09:35:11 2026

@author: sri4s
"""

############  TYPE CONVERSION

print("-----------------------")
print("2. Explicit type conversion")

print(int(2.999999))
print ("Converting Integer to anothe type of data -- Data conversion")
num = 10
print(type(num), num)
float_val = float(num)
str_val = str(num)
bool_val = bool(num)

print(float_val, type(float_val))
print(str_val, type(str_val))
print(bool_val, type(bool_val))

print("Float to int, string, bollean type conversions")
val = 4.59
print(val, type(val))
int_val = int(val)
print(int_val, type(int_val))
str_val = str(val)
print(str_val, type(str_val))
bool_val = bool(val)
print(bool_val, type(val))

####   MY PRACTICE
string1 = "ramesh"
list1 = list(string1)
print(list1)

tuple1 = tuple(string1)
print(tuple1, type(tuple1))


################

print("Converting string to integer, str, bool, list, set and tuple data typles")

s= "4563"

print(int(s),type(int(s)))
print(float(s))
print(bool(s))
print(list(s))
print(tuple(s))
print(set(s))

print("""Converting string with alphets in the value to 
      integer, str, bool, list, set and tuple data typles""")

s = "ramesh"
print(s, type(s))
print(bool(s))
print(list(s))
print(tuple(s))
print(set(s))

###  print(int(s))       == results in  value error


s = list("a","r","y",'a')
print(str(s))
























