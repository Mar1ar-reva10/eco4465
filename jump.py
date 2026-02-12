def bob(a,b):
    '''
    DOCSTRING
    The bob function takes two arguments (either int or float)
    and returns the sumation, division, multiplication, and division
    of the arguments.
    >>> bob (2,1)
    (3,1,2,2)
    '''
    add = a+b
    sub = a -b 
    mul = a* b
    div = a/b
    return (add, sub, mul, div)
#  this is what you would do in other file to import the current file import jump
# with the arguments print(jump.bob(5,10))
