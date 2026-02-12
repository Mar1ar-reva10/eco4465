print (' Maria Arevalo PID 6500102')
print ('#1\n--------------')
x = float(input ('What is the Value of x?'))
R = 3*x**5 + 2*x**4 - 5*x**3 - x**2 + 7*x - 6
print (f'{R:0.0f}')
print ('#2\n--------------')
y = float(input ('What is the Value of x?'))
Hr1 = (y*3 + 2)
Hr2 = Hr1*y -5
Hr3 = Hr2*y -1
Hr4 = Hr3*y + 7
Hr5 = Hr4*y -6 
print (f'{Hr5:0.0f}')
print ('#3\n--------------')
P = float(input('What is the amount of the loan?'))
t = float(input('What is the lenght of the loan in years?'))
r= float(input('What is the APR?'))
one = (r*P)
two = (1-(1+(r/1200))**(-12*t))
three = two * 1200
month_pay = one/three
total_amnt = month_pay*12*t
total_i = total_amnt - P
print (f'Your monthly payment is: {month_pay:0.1f}')
print (f'Your total interest paid is : {total_i:0.1f}')
print (f'Your total amount paid is : {total_amnt:0.1f}')
print ('#4\n--------------')
B = float(input('What was your receipt amount?'))
State_tax = B*0.06
sales_tax = B*0.015
Purchase_amnt = B - State_tax - sales_tax
print (f' Your purchase amount is: {Purchase_amnt:0.2f}') 
print (f' Your state tax is:       {State_tax:0.2f}')
print (f' Your county tax is:      {sales_tax:0.2f}')
print ('                          -------')
print (f' Your total is:           {B}')
print ('#4 correct\n--------------')
B_2 = float(input('What was your receipt amount?'))
Purchase_amnt_2 = B_2 / 1.075
s_t = Purchase_amnt_2*0.06
l_t =  Purchase_amnt_2*0.015
print (f' Your purchase amount is: {Purchase_amnt_2:0.2f}') 
print (f' Your state tax is:       {s_t:0.2f}')
print (f' Your county tax is:      {l_t:0.2f}')
print ('                          -------')
print (f' Your total is:           {B}')
print ('Why is the result from method one different than method 2 if 6% of 452.24 is 27.13')
print('#5\n---------------')
amnt = float(input('Enter your dollar amount:'))
bucks_100 = amnt // 100
bucks_50 = (amnt % 100) // 50
bucks_20 = (amnt % 50)// 20
bucks_10 = (amnt % 20) // 10
bucks_5 = (amnt % 10)// 5
bucks_1 = (amnt % 5) // 1
quarters = (amnt % 1) // 0.25
dimes = (amnt % 0.25) // 0.10
nickles = (amnt % 0.10) // 0.05
pennies = (amnt % 0.05) / 0.01
print (f'$100 Bills:  {bucks_100:0.0f}')
print (f'$50 Bills:   {bucks_50:0.0f}')
print (f'$20 Bills:   {bucks_20:0.0f}')
print (f'$10 Bills:   {bucks_10:0.0f}')
print (f'$5 Bills:    {bucks_5:0.0f}')
print (f'$1 Bills:    {bucks_1:0.0f}')
print (f'Quarters:    {quarters:0.0f}')
print (f'Dimes:       {dimes:0.0f}')
print (f'Nickels:     {nickles:0.0f}')
print (f'Pennies:     {pennies:0.0f}')
               
