print('=' * 20)
print('10 TERMOS DE UMA PA')
print('=' * 20)
t1 = int(input('Primeiro termo: '))
r = int(input('Razão: '))
décimo = t1 + (10 - 1) * r
for c in range(t1, décimo + r, r):
    print(f'{c}', end='-> ')
print('ACABOU')
