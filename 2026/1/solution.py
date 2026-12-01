import pandas as pd
import numpy as np

# Part 1
df = pd.read_table("input.txt", header=None) # get DataFrame
s = df[0] # convert to Series
vc = s.value_counts() # convert to counts
t3 = vc.index[0:3].array # find top 3
output1 = np.prod(t3)
print(output1)

# Part 2
b3 = vc.index[-3:].array
output2 = np.prod(b3)
print(output2)
