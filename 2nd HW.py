print ('Maria Arevalo PID 6500102')
print ('1\n-----------------------')
a = list(range(1,1000001,1))
print (max(a))
print (min(a))
print (sum(a))
print ('2\n-----------------------')
b = [5,1,3,10]
print (b)
c = [A*10 for A in b]
print (c)
print ('3\n------------------------')
d = [1,3,5,2,11,7,8,10]
print (d)
e = ['odd' if (B%2==1) else 'even' for B in d]
print (e)
print ('4\n-------------------------')
g = [(i*(i+1)) for i in range(10)]
print (g)
print ('5\n-------------------------')
h = list(range(1, 11,1))
i = [sum([e**2 for e in h])]
print (i)
j = [(sum(h))**2]
print(j)
P = [(sum(h))**2 - sum([e**2 for e in h])]
print (P) 
o = list(range(1,15000,1))
n = [(sum(o))**2 - sum([e**2 for e in o ])]
print (n)
print ('6\n-------------------------')
Y = [823, 1055,869,1449, 692, 639, 1852, 272, 1851, 719]
c_o = 126
c_1 = 0.92
t = 0.28
C = [round(c_o + c_1 * y * (1-t),2)for y in Y]
print (C)
print ('7a\n-------------------------')
x = [8,2,11,6,5,4,12,9,6,1]
y = [3,10,3,6,8,12,1,4,9,14] 
x_bar = sum (x) / len(x)
y_bar = sum (y) / len(y)
den = sum((xi - x_bar)**2 for xi in x)
num = sum((xi - x_bar) * (yi - y_bar) for xi, yi in zip (x,y))
beta_1 = num / den
beta_0 = y_bar - beta_1* x_bar
print (f' B1: {beta_1:0.2f} and B2: {beta_0:0.2f} ')
print ('7b\n-------------------------')
y_hat = [round(beta_0 + beta_1 * xi, 2) for xi in x]
y_hat_mean = [(sum(y_hat) / len (y_hat))]
print (f' Yhat: {y_hat_mean} and Ybar: {y_bar}')
print ('7c\n-------------------------')
e = [round(yi - y_hi,2) for yi, y_hi in zip (y,y_hat)]
print (e)
print ('8\n---------------------------')
two = [(gi*2)for gi in range (1001)]
three = [(gi*3)for gi in range(1001)]
four = [(gi*4)for gi in range (1001)] 
five = [(gi*5)for gi in range (1001)]
six = [(gi*6)for gi in range (1001)]
print (two)
print (three)
print (four)
print (five)
print (six)
common = [x for x in two if x in three and x in four and x in five and x in six]
print (f'Common to all lists {common}') 
