import sys
import math
import bisect
import re
import hashlib
from math import gcd,floor,sqrt,log, prod
from collections import defaultdict as dd, deque
from bisect import bisect_left as bl, bisect_right as br

sys.setrecursionlimit(100000000)

ceil   =lambda x: int(x) if(x==int(x)) else int(x)+1
ceildiv=lambda x,d: x//d if(x%d==0) else x//d+1

mod=1000000007


def get_input():
    filename = './input.txt'
    filename ='./test.txt'
    with open(filename, 'r') as file:
        input = []
        curr = []
        for line in file:
            if line == '\n':
                input.append(curr)
                curr = []
                continue
            line = line.replace('\n', '')
            curr.append(line)

        input.append(curr)

        for i, _ in enumerate(input[:-1]):
            input[i].pop(0)

        for i, _ in enumerate(input[-1]):
            input[-1][i] = input[-1][i].split(': ')
            input[-1][i][0] = [int(x) for x in input[-1][i][0].split('x')]
            input[-1][i][1] = [int(x) for x in input[-1][i][1].split(' ')]

        return input

input = get_input()
shapes = input[:-1]

[print(row) for row in input]
