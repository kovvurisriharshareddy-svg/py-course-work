# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 09:34:41 2026

@author: sri4s
"""

### string methods

# syntax -- obj.method_name()
## CASE CONVERSION METHODS
s =  " The sky is blue and the ocean is blue"
print(s.lower())
print(s.upper())
print(s.capitalize())
print(s.title())
print(s.swapcase())

### WHITE SPACE REMOVAL METHODS

s = '       blue sky      '
print(s)
print(s.strip())
print(s.lstrip())
print(s.rstrip())

s = '@@@@@@blue sky@@@@@@@@@'
print(s)
print(s.strip('@'))
print(s.lstrip('@'))
print(s.rstrip('@'))

## SU=ub string index finding
# 
s = 'The sky is blue and the ocean is blue'

print(s.index("e"))
print(s.index('is'))
### print(s.index("z"))

s = 'The sky is blue and the ocean is blue'

print(s.find("e"))
print(s.find('is'))
print(s.find("z"))

s = 'The sky is blue and the ocean is blue'
print(s.count("e"))
print(s.count("is"))
print(s.replace("blue" , "vast"))
print(s.replace("e", "i"))

s = 'The sky is blue and the ocean is Blue'
print(s.lower().replace("blue" , "vast"))
print(s.title().replace("Blue" , "vast"))

s = 'The sky is blue and the ocean is Blue'
a = s.split()
print(a)
print(s.split("is"))

######### JOIN FUNCTION
print("".join(a))
print(" ".join(a))
print("-".join(a))


name = "ram, sam, sanju, siva"
print('\n'.join(name.split(",")))

name = "ram, sam, sanju, siva"
b = name.split()
print("\n".join(b))

name = "ram, sam, sanju, siva"
print(name.replace(",", '\n'))























