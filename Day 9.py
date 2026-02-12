import urllib.request
url = 'https://raw.githubusercontent.com/AlR0d/courses/main/data/auto.csv'
raw_data = str()
for i in urllib.request.urlopen(url):
    raw_data += i.decode('utf-8')
price = list()
mpg = list()
for i in raw_data.split('\n')[1:-1]:
    p, m = i.split(',')[2:4]
    price.append(int(p))
    mpg.append(int(m))
data = {'price': price, 'mpg': mpg}
print(data['mpg'])
# list comprehension and dictionary what we are ding is to put the csv into a a string
# then i'm extracting the info and importing it to
# FUNCTIONS
def bob(a,b): # a and b are arguments things that you pass into a funcgtion
    y = a + b
    return y
print(bob(a=2, b=10))
print(bob(100,50))
for i, j in zip([1,2,3],[10,11,12]):
    print(bob(i,j))
# to do multiple things at the time
def bob(a,b):
    add = a + b
    sub = a - b
    mul = a * b
    div = a/b 
    return (add, sub, mul, div)
print(bob(a=2, b=10))
print(bob(100,50))
for i, j in zip([1,2,3],[10,11,12]):
    print(bob(i,j))
# use FUNCTIONAL PROGRAMMING to do everythingggggg
import jump
print(help(jump.bob))
