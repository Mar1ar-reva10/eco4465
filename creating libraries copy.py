def superman (a,b , c=100):
    y = a + b + c
    return y
# very nayive way to do stuff
# how to write functions you want with undefined numbers of argfuments
def batman(*args):
     x = 0

     for i in args:
         x += i
     return x
print(batman(1,2,5,6,7,8))
