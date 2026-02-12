# Truth Tables (#Main logical statements)
# 1. 'and'
# 2. 'or'
# 3. 'not'
print(True ==1)
print(True ==0)
print(False==0)
# AND
# (1 and 1) -> 1
# (1 and 0) -> 0
# (0 and 1) -> 0
# (0 and 0)-> 0
print(True and True)
print (True and False)
print (False and True)
print (False and False)
#OR
# (1 or 1) -. 1
# (1 or 0) -> 1
# (0 or 1) -> 1
# (0 or 0) -> 0
print(True or True)
print (True or False)
print(False or True)
print(False or False)
#NOT
# not 1-> 0
#not 0 ->1
print(not True)
print(not False)

#SWITCHES
x = int(input('Enter numeric day of the week (1-7): '))
if (x==1):
    print('Su')
elif (x==2):
    print('Mo')
elif (x==3):
    print('Tu')
elif (x==4):
    print('We')
elif (x==5):
    print ('Th')
elif (x==6):
    print('Fr')
elif(x==7):
    print('Sa')
else:
    print('Number must be between 1 and 7')
days = {1:'Su', 2:'Mo', 3:'Tu', 4:'We',5:'Th',6:'Fr',7:'Sa'}
y = int(input('Enter numerica day of the week (1-7):'))
print(days[y])
r = list(days.values())
print (r)
print(r[y-1])
#LOOPS
# two types of loops
# 1. 'while' -> are considered conditional loops
# 2. 'for' -> are considered item based loops
x = 'superman, batman, spiderman'
for i in x.replace(' ', '').split(','): # if i dont put replace it will just put letter by letter 
    print(i)
y = [5,13,7,22]
for i in y:
        print(f'{i}, {1*2}, {i**2}')
for i,v in enumerate(y):
    print(i,v)
for i,v in enumerate(y, start=100):
    print(i,v)
i = 1
while (i<=10):
    print('HELLO')
    i = i +1
x = ['bob', 'jane', 'lucy', 'diana']
y = [25, 33, 88, 62]
xy = dict(zip(x,y))
for i in xy.keys():
    print(f'Hello {i.capitalize()}, how is it going?') # you could use title too
for v in xy.values():
    print(100*v)
for k,v in xy.items():
    print(f'Hello {k.title()}, you owe me ${v:0.02f}.')
    
x = ['1', '2', '3']
y = ['a', 'b']
for i in y:
    for j in x:
        print(i*j)
        
x = [2,3,4]
y = list(map(str,x))
print (y)

x = list(str,range(12,11)) + ['A', 'K', 'Q', 'J'] 
y = ['H', 'S','C','D']
for i in y:
    for j in x:
        print(i+j)

CARDS = list()
for i in x:
    for j in y:
        CARDS.append(i*j)
print(CARDS)

def superman(x):
    return 5 * x
print(superman(10))

x = [5,10,15,20]

y=list()
for i in x:
    y.append(superman(i))
print(y)

z = list(map(superman, x))
print(z)
