# lISTS
x = list(range(-10, 11,1)) # the end plus one 
print (x) # 1 de uno en uno si pongo 2 de dos en dos
v = list(range(-10,11,5))
print (v)
x = ['Micro', 'International Macro', 'Econometrics']
print (x) # put an index to recall only one or two elements
print(x[2])
print(len(x)) # tells me the mumber of componentes 
print (x[:2]) # the ones before
y  = [5, 11, 3,7,1]
print(y)
print(sorted(y))
print(y)
#.sort replaces the list with another sorted list so it replaces y
y.sort()
print(y)
print(sorted(x, reverse = True))
x.append('Seminar')
print (x)
x.insert(1, 'Macro')
print(x)
# you can append an input
z = input('Name:')
x.append(z)
print(x)
del x[2]
print(x)
x.clear()
print(x)
del (x) # is gonna deleted forever form the system you can't recall it
# help function c print(help.list.sssort()
#upacking
x = [1,2,3,4,5] # elemts of that arry assigning variables 
a,b, *c = x
print(a)
print(b)
print(c)
p = ['bob','smith', 'micro','macro','econometrics']
fname, lname, *courses = p
print(fname)
print(lname)
print(courses)
#indexing
# pack via the zip fucntion
h = ['Bob', 'Jane', 'Lucy']
i = ['Smith','Rodriguez','Doe']
z = list(zip(h,i))
print(z) # same number of the one you have an are giving
print(z[1][1][3:5])
M = [[ 'a11', 'a12', 'a13'],['a21','a22', 'a23'],['a31','a32', 'a33']]
print(M)
print(M[1][2])
o = list(range(20,31,1))
print(x)
print(max(o))
print(min(o))
print(sum(o))
print(sum(o)/len(o))
x= ['micro','Macro','Seminar']
y= '--'.join(x)
print(y) # you need to convert the list into a string becaus ejoint is only aplied t string
#go back from string to list
z = y.split()
print(z)
z = y.split(',')
a = 'bob**-jane**-lucy'
b = a.split('**-')
print(b)
# List comprehension
U = [2,10,33]
Y = [E*2 for E in U]
print(Y)
P = list(range(1,101,1))
y = [e *2 if(e % 5==0)else e for e in P]
print(y)
z = [1 if (e%5==0) else 0 for e in P]
print(z)
a =['div by 5' if (e%5==0) else 'div by 3' if (e%3==0) else '6-7' for e in P]
print(a)
#for example 15 is divide by three too so because the first condition is satidifed it looks into that one
#modulist divisioon for the 5th quetsion he used >
