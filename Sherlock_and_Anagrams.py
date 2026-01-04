#!/bin/python3

import math
import os
import random
import re
import sys
from collections import Counter

#
# Complete the 'sherlockAndAnagrams' function below.
#
# The function is expected to return an INTEGER.
# The function accepts STRING s as parameter.
#

def sherlockAndAnagrams(s):
    # Write your code here
    substrings=[]
    for i in range(len(s)):
        for j in range(i+1,len(s)+1):
            substrings.append(s[i:j])
    sorted_substring=[]
    for sub in substrings:
        sorted_substring.append(''.join(sorted(sub)))
    freq=Counter(sorted_substring)
    count=0
    for k in freq.values():
        count+=k*(k-1)//2
    print(count)

if __name__ == '__main__':
    s=str(input("enter string : "))
    sherlockAndAnagrams(s)