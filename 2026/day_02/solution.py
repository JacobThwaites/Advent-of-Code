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
    # filename ='./test.txt'
    with open(filename, 'r') as file:
        input = []
        for line in file:
            return list(line)

        return input

input = get_input()

def get_distances():
    pattern = 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'
    distances = dd(dd)

    for i, char1 in enumerate(pattern[:6]):
        for j, char2 in enumerate(pattern[i+1:i+7]):
            distances[char1][char2] = j-i+(i+1)

    return distances

distances = get_distances()

def solve(input):
    total = 0
    curr = "r"

    for char in input:
        distance = distances[curr][char]
        total += distance
        curr = char

    return total

ans = solve(input)
# print(ans)


# Part 2

def find_best(pattern, curr_letter, distances):
    max_distance = 0
    max_index = -1

    for i, char in enumerate(pattern):
        distance = distances[curr_letter][char]

        if distance > max_distance:
            max_distance = distance
            max_index = i

    return max_index

def rearrange(pattern, distances):
    curr = 'r'
    new_pattern = []
    new_distance = 0

    while len(pattern):
        best_index = find_best(pattern, curr, distances)
        letter = pattern.pop(best_index)
        new_distance += distances[curr][letter]
        curr = letter
        new_pattern.append(letter)

    print(''.join(new_pattern))
    return new_distance


ans = rearrange(input, distances)
print(ans)
