n = int(input('Digite um numero para ver a fatorial dele: '))
c = n
f = 1
while c > 0:
    print(f'{c}', end='')
    print(' x ' if c > 1 else ' = ', end='')
    f *= c
    c -= 1
print(f'O fatorial de {n} é {f}')
