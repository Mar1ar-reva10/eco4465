print('*** ACME Ledger ***')
print('Commands: C:credit,D:debit, T:transactions, R:print commands E:exit')
run = True
index = 0
balance = 0
transactions = dict()
while run:
    command = input('Enter command: ').strip().upper() #remove any spaces and put it upper case
    if command == 'E':
        print('Exiting Ledger')
        run = False
    elif command == 'B':
        print(f'Your current balance is ${balance:0.2f}')
    elif command == 'C':
        cr = float(input('Enter credit amount: $').strip().replace(',','')) # float so you can do math on it
        balance += cr # += original value whatever the value of balance is and add
        transactions[index] = cr
        index += 1
    elif command == 'D':
        db = float(input('Enter debit amount: $').strip().replace(',',''))
        balance -= db
        transactions[index] = -db
        index +=1
    elif command == 'T':
        for k,v in transactions.items():
            print(k,v)
    elif command == 'R':
        print('Commands: C:credit,D:debit, T:transactions, R:print commands E:exit')
    else:
        print('Not a recognized command.Try again!\n(hit \'R\' to repeat acceptable commands)')
