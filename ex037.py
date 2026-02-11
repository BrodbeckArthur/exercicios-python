n = int(input('Digite um numero: '))
print('''Qual será a base de conversão?'
[1] para binário:
[2] para octal:
[3] para hexadecimal''')
opção = int(input('Sua opção: '))
if opção == 1:
    print(f'O numero {n} na base binária é {bin(n)[2:]}')
elif opção == 2:
    print(f'O numero {n} na base octal é {oct(n)[2:]}')
elif opção == 3:
    print(f'O numero {n} convertido para hexadecimal é {hex(n)[2:]}')
else:
    print('OPÇÃO INVALIDA!')
