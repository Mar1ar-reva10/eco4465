# TUPLES (Very similar to lists but you can't change it)
x = [1,2,9]
x[1]=100
print(x)
y = (1,5,9)# you can't change it
z = tuple (x)
print (z)
# SETS Behave the same as mathematical sets you can't have the duplicates
x = {1,1,1,2,2,2,3,3,3}
print (x)
p = {4,8,12,33,56}
t = {1,10,56,8}
# union (p u t)
print (p.union(t))
# intersec (p n t)
print (p.intersection(t))
# complement is everithing in p but not in t
print(x.difference(t))
#symetric difference (elements in neither inp and t
print(x.symmetric_difference(t))
# dictionaries, made up of key and values pair
x = {'canada': 1.643, 'china': 14.721, 'france': 2.603}
print(x.keys())
print(x.values())
print(list(x.keys())[1])
print(list(x.values())[2])
print(x['france'])
x ['haiti'] = 0.013
print (x)
x.update({'mexico': 1.0176, 'venezuela': 0.0658})
print(x)
del x ['china']
print(x)
x['canada'] = 10 #if a key already exist if you try to add a new key with the same name 
print(x)
x.update({'canada':200})
print(x)
x[25] = 33 # keys doesn't have to be strings only
# they are capitalize sensitive so if you input a new key with caps
x = ['bob', 'larry', 'lucy']
y =[25,33,98]
a = dict(zip(x,y))
print(a)
y = [[25,33,98],[22,13],65]
b = dict(zip(x,y))
print (b)
print (b['bob'])
print(b.get('bob')) # same as indexing
x = {'canada':1.65, 'china':4.58,'france':1.03,'haiti':0.02}
a= [k for k in x.keys() if len(k)==5] # the legnth is how many characters 
print(a)
b = [v for k,v in x.items() if len(k)==5]
print(b)
c = [(k,v) for k,v in x.items() if len(k)==5]
print(c)
d = {k:v for k, v in x.items() if len(k)==5}
print(d)
e = [(k,v) for k,v in x.items() if v > 1.5]
print (e)
#conditional statements
# BLOCK 1
#     BLOCK 2
#         BLOCK3
#     BLOCK 2
# BLOCK 1
x = 15
print(x == 15)
print(x > 15) # we are checking the conditional for trues
# the way it works is that6 if block 1 is false it will jump to block 2 however if its true it will jump back to block 1 and skip 2,3
age = int(input('Enter your age: '))
if (age >= 21):
    if (age < 25) or (age >= 65):
        print ('Your price is $4.50')
    else:
        print('Your price is $12.99')
else:
    print('You are too young to drink.') # this is price discrimination
# if it false it wil move to block 3 if its true each one they'll move 
