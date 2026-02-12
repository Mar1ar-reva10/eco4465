print ('Maria Arevalo PID 6500102')
print ('1\n-----------------------')
I = input('Input integers:')
integers = [int(i) for i in I.replace(',',' ').split()]
Alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z'] 
def crazy(*args):
    y = []
    has_printed_sum = False
    for X in args:
        if X >= 1 and X <= 26:
            y.append(Alphabet[X - 1])
            if not has_printed_sum:
                print(sum(integers))
                has_printed_sum = True
        else:
            print('function inputs must be between 1 and 26, inclusevely')
            break
    return y
letters = crazy(*integers)
words = ''.join(letters)
if words:
    print(words)
print('---------------------------')
print('2\n---------------------------')
def cats():
    for a in range(1,23):
        for b in range(1,23):
            for c in range(1,23):
                if a != b != c and a!= c:
                    if a * b * c == 360:
                        if a + b + c == 23:
                            return a, b, c
    return None
result = cats()
if result:
    a, b, c = result
    print(f'The age of Snowball I is: {a}')
    print(f'The age of Snowball I is: {b}')
    print(f'The age of Snowball I is: {c}')
else:
    print('No solution found')
print('---------------------------')
print('3\n---------------------------')
import urllib.request
url = 'https://raw.githubusercontent.com/AlR0d/courses/main/data/sequence_sum.txt'
data = str()
for line in urllib.request.urlopen(url):
    data += line.decode('utf-8')
numbers = [int(num) for num in data.split()]
sequence_sums = []
current_sum = 0
for num in numbers:
    if num == 0:
        if current_sum > 0:
            sequence_sums.append(current_sum)
            current_sum = 0
    else:
        current_sum += num 
if current_sum > 0:
    sequence_sums.append(current_sum)

print(f'Sequence sums:{sequence_sums}')
print(f'Maximum: {max(sequence_sums)}')
print(f'Minimum: {min(sequence_sums)}')
print(f'Average:{sum(sequence_sums) / len(sequence_sums):0.2f}')
print('---------------------------')
print('4\n---------------------------')
import urllib.request
url_2 = 'https://raw.githubusercontent.com/AlR0d/courses/main/data/signal.txt'
data = str()
for line in urllib.request.urlopen(url_2):
    data += line.decode('utf-8')
numbers_2 = [int(num) for num in data.split()]
greater_than_zero = 0
equal_to_zero = 0
less_than_zero = 0
for i in numbers_2:
    if i > 0:
        greater_than_zero += 1
    elif i == 0:
        equal_to_zero += 1
    else:
        less_than_zero += 1

print(f' Greater than zero: {greater_than_zero}')
print(f' Equal to zero: {equal_to_zero}')
print(f'Less than zero: {less_than_zero}')
print('---------------------------')
print('5\n---------------------------')
import urllib.request
url_3 = 'https://raw.githubusercontent.com/AlR0d/courses/main/data/meaning_of_life.txt'
for line in urllib.request.urlopen(url_3):
    data += line.decode('utf-8')
if '42' in data:
    index = data.index('42')
    print (f'{index}')
else:
    print ('The menaing of life could not be found.')
print('---------------------------')
print('6\n---------------------------')
url_3 = 'https://raw.githubusercontent.com/AlR0d/courses/main/data/meaning_of_life.txt'
data = str()
for line in urllib.request.urlopen(url_3):
    data += line.decode('utf-8')
data = data.replace(' ','').replace('\n','').strip()
def dificil(str_seq,num_ad):
    max_product = 0
    best_seq = ''
    best_index = 0
    for i in range(len(str_seq) - num_ad + 1):
        seq = str_seq[i:i + num_ad]
        product = 1
        for digit in seq:
            product *= int(digit)
        if product > max_product:
            max_product = product
            best_seq = seq
            best_index = i
    return best_seq, max_product, best_index
seq, product, index = dificil(data,20)
print(f'\n20 adjacent digits:')
print(f' The 20-digit sequence: {seq}')
print(f'Product: {product}')
print(f'Starting at index: {index}')
print('---------------------------')
print('7\n---------------------------')
key = [184,225,336,134,21,284,500,449,105,871,24,898,879,
       933,633,199,362,14,123,506,947,625,311,569,102,146,
       426,385,11,579]
alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v',
            'w','x','y','z',' ','.','?',',']
message = '633-449-426-879-102-426-500-633-123-449-579-426-105-426-506-449-633-947-500-449-506-426-105-426-311-633-947-898-134-426-933-21-625-21-14-426-225-21-426-184-225-898-21-426-506-633-426-500-21-506-426-506-449-105-123-426-879-21-123-123-184-500-21-426-633-947-506-426-506-633-426-102-633-947-385-426-426-506-449-21-102-426-184-14-21-426-311-184-506-336-449-105-933-500-426-879-102-426-21-625-21-14-102-426-879-633-625-21-385-426-426-225-947-506-579-426-449-633-199-21-284-947-898-898-102-426-506-449-21-426-24-21-102-426-506-633-426-134-21-336-633-134-21-426-506-449-105-123-426-879-21-123-123-184-500-21-426-14-21-184-336-449-21-134-426-102-633-947-385-426-426-105-426-184-879-426-105-933-426-362-947-105-506-21-426-184-426-225-105-506-426-633-284-426-184-426-225-105-933-134-579-426-102-633-947-426-123-21-21-579-426-184-933-134-426-134-21-123-199-21-14-184-506-21-898-102-426-933-21-21-134-426-102-633-947-14-426-449-21-898-199-385-426-426-105-426-24-933-633-311-426-102-633-947-426-449-184-625-21-426-225-21-21-933-426-123-506-947-134-102-105-933-500-426-21-336-633-933-633-879-105-336-123-426-184-506-426-284-105-947-426-284-633-14-426-184-426-284-21-311-426-102-21-184-14-123-426-933-633-311-579-426-123-633-426-105-426-506-449-633-947-500-449-506-426-102-633-947-426-311-633-947-898-134-426-24-933-633-311-426-506-449-21-426-184-933-123-311-21-14-426-506-633-426-506-449-21-426-284-633-898-898-633-311-105-933-500-426-362-947-21-123-506-105-633-933-385-385-385-311-449-184-506-426-105-123-426-506-449-21-426-134-105-284-284-21-14-21-933-336-21-426-225-21-506-311-21-21-933-426-184-933-426-21-336-633-933-633-879-105-123-506-426-184-933-134-426-184-933-426-21-336-633-933-633-879-21-506-14-105-336-105-184-933-22'
def decode_message(coded, KeY, alphabet):
    KEY = coded.split('-')
    result = ''
    for i in KEY:
        number = int(i)
        if number in KeY:
            local = KeY.index(number)
            result = result +alphabet[local]
        else:
            result = result + '?'
    return result
decoded_text = decode_message(message,key,alphabet)
print(decoded_text)
print('---------------------------')
print('8\n---------------------------')  
response = 'an economist is an overly educated professional highly paid to guess wrong about the economy. while an econometrician, on the other hand, is an overly educated the other hand, professional that is highly paid to use computers to guess wrong about the economy.'   
def encode_message(txt, key_list, alphabet_list):
    encode = []
    for char in txt.lower():
        if char in alphabet_list:
            index = alphabet_list.index(char)
            encode.append(str(key_list[index]))
        else:
            encode.append('?')
    return '-'.join(encode)
encoded_message = encode_message(response, key, alphabet)
print(encoded_message)




























    
    
