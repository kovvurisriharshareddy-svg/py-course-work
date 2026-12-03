# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 09:46:12 2026

@author: sri4s
"""
amount = int(input())
pen = 7
pencil = 2

no_pens = amount//pen
no_pencils = (amount-(no_pens*pen))//pencil
print("Total num of pens, pencilc are :", no_pens, no_pencils)



######### Conditinal statements
## solvin a problem

biryani = 150
salary = int(input("salary earned today"))

if salary >= biryani:
    print('I had biryani for dinner')
else:
    print(' i had snacks')