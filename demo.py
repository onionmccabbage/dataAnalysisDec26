import numpy as np

arr1 = np.array

# defining functions (why and how)
def makeInt(x): # triple-quotes is a 'docstring'
    '''This function will try to convert the incoming 'x' to an integer'''
    if type(x) == float:
        return int(x) # cast it as an integer
    elif type(x)==str:
        temporaryFloat = float(x)
        temporaryInt = int(temporaryFloat)
        return temporaryInt

# here we will experiemnt with this function
f = 234632.363435356234565
# the left thing gets a value from the right thing
i = makeInt(f) # whaever you choose to put in the pbrackets gets passed as an argument
i
s = '4532.6523' # this is a string (round down)
d = makeInt(s)
print(  d  )

## import
# importing our own code
import utility as util # we often give short names to imported stuff

# we may use the imorted functionality
n = util.showToday()
print(n)


# we need stuff here
def fn():
    pass

# other bits go here
def other():
    pass

# a nice pretty idea
name = 'Python'
result = 'done'
n = 1244234.45853433243532345656
print(f'The result is {result} using {name} gives us {n:0.2f}')











