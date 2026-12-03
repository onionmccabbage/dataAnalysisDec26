# this is a comment in Python
a = 6  # integer
b = 4.8 # float

type(a)

# data types in Python (also None )
c = False # or True (Boolean)

# There are also collection data types
s = 'this is a Collection of characters, known a a string'
# [] indicate we have a list
l = [4, 7, 3, 9, 4.2, -88, 0] # a list (an ordinal mutable collection of any data type)
# () indicates a tuple
t = (6, 3, -2, 88.8, 99) # an ordinal immutable collection of any data type
# indexing and slicing
s[5] # i
print( s[5], type(s) ) # a statement to output some values
l[5]
# slicing lets us grab a section of a collection
s[10:23] # slicing is always [start:stop-before]



# Python code syntax
# conditional logic (always logical)
# < > <= >=   !=   also and or 
if s[10] == 'c' and 1==1: # double-equal always checks equality
    print('yes')
elif s[10] == 'C': # we may have as many elif dtatements as we choose
    print('caps')
else:
    print('no')

# loops and code blocks
num_spaces = 0

for char in s:
    if char == ' ':
        num_spaces += 1 # increment by one
    # print(char)# here we iterate over a collection

# a code block begins with a colon : and ends when we no longer indent our code
print(num_spaces) 

