# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 14:11:53 2026

@author: sri4s
"""

#### CONDITIONAL STATEMTS

##1 .CHOOSE FOOD BASED ON WALLLET

amount = int(input("enter the amount of money you have: "))
biryani_price = int(input("enter biryani price"))

if amount >= biryani_price:
    print("eats biryani")
else:
    print("eat snacks")