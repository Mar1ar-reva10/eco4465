with open('file name', 'r') as file:
    x = file.read()
print(X)
# you use w for write and a for append (read = r)
names = ['hobbes', 'calvin', 'susie', 'rosalyn']
emails = ['h@acme.com', 'c@acme.com' , 's@acme.com' , 'r@acme.com']
people = dict(zip(names,emails))
 with open('file name', 'w') as file:
     file.write('Name,Email\n')
     for k,v in people.items()
         file.write(f'{k},{v}\n')
with open('file name', 'w') as file:
    for i, v in enumerate(names, start = 100):
        file.write(f'{i}.{v}\n')
# how to read from the internet
import urlib.request
url = 'htttps://wkencnnndeice'
words = str()
for i in urllib.request.urlopen(url):
    words += i.decode('utf-8')

print(words.split()[:10])
print(words_list) #all the words 
