# we will explore Data Analysis in Notebooks
# we always import the required libraries at the top
import numpy as np # numerical python for analysing numerical data
import pandas as pd # python and data analysisssssssssss

# Numpy brings additional data types to python
# an array is a matrix of values
l = [(1,2,3,4,5), (5,4,3,2,1), (1,2,3,4,5)]
arr1 = np.array(l ) #, ndmin=2)
arr1

# arange is another type from Numpy
# Pandas also brings additional data types
# in particular, Series and DataFrame
# the dataFrame is the most commonly used
df = pd.DataFrame(l) # Capitalize the 'D' of DataFrame!!
df