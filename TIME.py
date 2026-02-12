import time
start = time.time()
N = 100000000
total = 0
for i in range (1, N+1):
    total = total + 100 + i/100
print(total/N)
end = time.time()
print(f'Run time: {round(end - start, 4)} seconds!')
# TIOME RUNNING THE CODE
# In fortran
import time
import numpy as np
start = time.time()
N = 100000000
i = np.arange(1,N+1)
total = np.sum(100 + i/100)
print(total / N)
x = [10,20.0,30.0,'40',50]
z = np.array(x)
print (type(x))
x = [10,20,20,40,50,60]
z = np.array(x)
# reshape 1darray into 2darray as 3x2
z.shape =(3,2)
print(z)
# how to extratct array dimensions 
print(z.ndim)
print(z.shape)
print(z.size)
print(len(z))
# the whole array become float if theres a float element and if theres a string it will be a string
#get data types
print(z.dtype)
# some useful array
