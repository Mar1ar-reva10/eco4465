# global vs local name space
y = 'jupyter' # when I print this one it would be y the other y woukd not overide

def rabbit (a):
    global y
    y = a/2
    return y
print(rabbit(10))
print(y)

def cat(a):
    y = rabbit(a)
    return y
print(cat(20))

def cat(a):
    def rabbit(a):
        y = a/2 # if I wan tiot to be local I define it inside the global
        return y
    return rabbit(a)
print(cat(20))

def cat(a,b):
    if b == 0: # because you can't divide by zero you have to do it so that it doesn't torugh and erro and yoi can run all your code 
        print('Cannot divide by zero.')
    else:
        y = a/b
        return y
print(cat(20,0))
print('happy')

x = 10
print(isinstance(x, (int, float)))

# LAMBDA
superman = lambda x: 2 * x 
print(superman(5))

# if you wnat to do two
superman = lambda x, y: y * x # one time function is a shrotcut 
print(superman(5,10))

# with def
def cat(a,b):
    y = superman(a,b)
    return y
print(cat(10,5))

def clean_up(x):
    '''
    Removes unwanted spaces and special characters from a list of strings.
    >>> clean_up([' bob', '!lucy])
    [bob, lucy]
    '''

    results = list()

    for i in x:
        i = i.strip('[]#?@ ').title()
        results.append(i)

    results.sort()
    return results

D = clean_up(['#miami','@miami', 'miami    '])
print(D) #cleaning data 
