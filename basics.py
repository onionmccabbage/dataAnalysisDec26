# this is a comment in Python
a = 6  # integer
b = 4.8 # float

type(a)

# data types in Python (also None )
c = False # or True (Boolean)

# There are also collection data types
s = 'this is a collection of characters, known a a string'
# [] indicate we have a list
l = [4, 7, 3, 9, 4.2, -88, 0] # a list (an ordinal mutable collection of any data type)
# () indicates a tuple
t = (6, 3, -2, 88.8, 99) # an ordinal immutable collection of any data type
# indexing and slicing
s[5] # i
print( s[5], type(s) ) # a statement to output some values
l[5]
# slicing lets us grab a section of a collection
print( s[10:23]  ) # slicing is always [start:stop-before]