# -*- coding: utf-8 -*-
"""
Created on Wed Jan 14 08:56:13 2026

@author: mikes
"""

prices = {
  "banana" : 4,
  "apple"  : 2,
  "orange" : 1.5,
  "pear"   : 3
}
stock = {
  "banana" : 6,
  "apple"  : 0,
  "orange" : 32,
  "pear"   : 15
}

total = 0
for key in prices:
    key = prices[key] * stock[key]
    print (key)

print (total)