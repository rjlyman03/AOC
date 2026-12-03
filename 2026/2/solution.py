import pandas as pd
import numpy as np

# Part 1
with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()
lstr = list(content)
# lstr = list('roygbvroygbvroygbv\n')
lstr.insert(0, 'r')
numDict = list(range(1,7))
letterDict = ['r', 'o', 'y', 'g', 'b', 'v']
d = dict(zip(letterDict, numDict))
counts = [0,0,0,0,0,0]
def read_colors(list_str):
    nums = list()
    for letter in list_str[:-1]: # last character is a newline
        num = d[letter]
        nums.append(num)
        counts[num-1] += 1
    npnums = np.array(nums)
    diff = npnums[1:] - npnums[:-1]
    output = sum(np.mod(diff, 6)) + (sum(diff == 0)*6)
    return output    
output1 = read_colors(lstr)
print(output1)

# Part 2
str2 = ''
for i in [1,6,5,4,3,2]:
    idx = i-1
    str2 += (counts[idx]*letterDict[idx])
str2 += '\n'
output2 = read_colors(str2)
print(output2)

