from collections import deque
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
            line = line.replace('\n', '')
            input.append(line)

        return input

input = get_input()
# [print(row) for row in input]

def find_nums(grid):
    nums = dd(tuple)
    for y, col in enumerate(grid):
        for x, val in enumerate(col):
            if val not in "#.":
                nums[val] = (x,y)

    return nums

num_coordinates = find_nums(input)

start = num_coordinates['0']
nums = [n for n in num_coordinates.keys() if n != '0']

def is_oob(x, y, grid):
    return x < 0 or y < 0 or y >= len(grid) or x >= len(grid[y]) or grid[y][x] == '#'


def find_distances(num, grid):
    x, y = num_coordinates[num]
    distances = {}
    queue = deque([(x, y, 0)])
    visited = {(x, y)}

    while queue:
        x, y, distance = queue.popleft()

        if grid[y][x] not in f'#.{num}':
            location = grid[y][x]
            distances[location] = distance

        for nx, ny in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
            if is_oob(nx, ny, grid):
                continue

            if (nx, ny) in visited:
                continue

            visited.add((nx, ny))
            queue.append((nx, ny, distance + 1))

    return distances

distances = {}

for num in num_coordinates.keys():
    distances[num] = find_distances(num, input)

def solve():
    min_distance = float('inf')

    def backtrack(distance_travelled: int, curr_num: str, remaining_nums: list):
        nonlocal min_distance
        if not len(remaining_nums):
            min_distance = min(min_distance, distance_travelled)
            return

        for i, num in enumerate(remaining_nums):
            distance_to_num = distances[curr_num][num]

            remaining_nums.pop(i)
            backtrack(distance_travelled+distance_to_num, num, remaining_nums)
            remaining_nums.insert(i, num)

    backtrack(0, '0', nums)

    return min_distance

ans = solve()
print(ans)


# Part 2

def solve():
    min_distance = float('inf')

    def backtrack(distance_travelled: int, curr_num: str, remaining_nums: list):
        nonlocal min_distance
        if not len(remaining_nums):
            distance = distance_travelled + distances[curr_num]['0']
            min_distance = min(min_distance, distance)
            return

        for i, num in enumerate(remaining_nums):
            distance_to_num = distances[curr_num][num]

            remaining_nums.pop(i)
            backtrack(distance_travelled+distance_to_num, num, remaining_nums)
            remaining_nums.insert(i, num)

    backtrack(0, '0', nums)

    return min_distance

ans = solve()
print(ans)