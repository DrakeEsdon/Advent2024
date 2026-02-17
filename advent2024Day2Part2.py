import numpy as np

#uses numpy to determine the diffs
def isSafe(levels):
    nplevels = np.array(levels)
    diffs = np.diff(nplevels)
    #all diffs are increasing or decreaseing
    if np.all(diffs > 0) or np.all(diffs < 0):
        #all diffs are within the bound
        if np.all(diffs <= 3 ) and np.all(diffs >= -3):
            print(levels)
            return 1
    return 0

#call isSafe with new level arrays
def isSafeWithDampener(levels):
    if isSafe(levels):
        return 1
    for i in range(len(levels)):
        if isSafe(levels[:i] + levels[i+1:]):
            return 1
    return 0
    

safe = 0

with open('input.txt', 'r') as f:
    for line in f:
        levels = line.split(' ')
        safe += isSafeWithDampener([int(level) for level in levels])
print(safe)