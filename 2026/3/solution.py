from itertools import combinations
from turtle import down

f = open("input.txt", "r")
lines = f.readlines()
height = len(lines)
width = len(list(lines[0]))
combos = [] # list of sets
count = 0
ordPairList = []
for i in range(height):
    line = list(lines[i])
    # print(line)
    j_indices = [j for j in range(width) if line[j] =='#']
    ordPairList += [(j, i) for j in j_indices]
    s = set(combinations(j_indices,2))
    combos.append(s)

for i in range(height):
    for t1, t2 in combos[i]:
        search_down = t2 - t1
        i_search = i + search_down
        if i_search <= (height-1):
            if set([(t1, t2)]) <= combos[i_search]:
                count +=1

print(count)

count2 = 0
ordPairSet = set(ordPairList)
for x1, y1 in ordPairList:
    for x2, y2 in ordPairList:
        if (x2 <= x1) & (y2 > y1):
            dx = x1-x2
            dy = y2-y1
            x3 = x2 + dy
            y3 = y2 + dx
            x4 = x3 + dx
            y4 = y3 - dy
            guessedSet = set([(x3, y3), (x4, y4)])
            if guessedSet <= ordPairSet:
                # for i in range(height):
                #    line = list(lines[i])
                #    for xi, yi in [(x1, y1), (x2, y2), (x3, y3), (x4, y4)]:
                #        if yi == i:
                #            line[xi] = "X"
                #    print(line)
                # print([(x1, y1), (x2, y2), (x3, y3), (x4, y4)]) 
                count2 +=1
print(count2)
