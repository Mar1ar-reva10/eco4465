import numpy as np
z = np.arange(18, 61, 10)
print(z)
z[1] = 99
print(z)
z = np.append(z, [100,200,300])
print(z)
#indexing numpy arrays
z = np.arange(1,11,1)
print(z)
print(z[0])
print(z[1])
print(z[-1])
print(z[-2])

print(z[[1,6,8]])
 
z = np.linspace(start=np.arange(1,7,1), stop=np.arange(10,7-,10), num=4)
print(z)

#[row, col]
print(z[1,0])
# entire row
print(z[1,:])
#entire col
print(z[: , 3])

print(z[1,[1,2,3]])
print(z[1:3,:]])
# CONDITIONAL STATEMENTS
z = np.arrange(0,11,1)
print(z)

print(z|[z >=5])
z = np.linspace((((starat = np.arange(1,7,1), stop
                   print([z%2 != 0])
