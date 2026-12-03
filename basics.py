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
