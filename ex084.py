dados = list()
inf = list()
mai = menor = totp = 0
while True:
    inf.append(str(input('Nome: ')))
    inf.append(float(input('Peso: ')))
    if len(dados) == 0:
        mai = menor = inf[1]
    else:
        if inf[1] > mai:
            mai = inf[1]
        if inf[1] < menor:
            menor = inf[1]
    dados.append(inf[:])
    inf.clear()
    totp += 1
    resp = str(input('Quer continuar?[S ou N] '))
    if resp in 'Nn':
        break

print(f'Foram cadastradas {totp} pessoas.')
print(f'O maior peso foi de {mai}Kg' , end='')
for p in dados:
    if p[1] == mai:
        print(f'[{p[0]}]' , end='')
print()
print(f'O menor peso foi de {menor}Kg' , end='')
for p in dados:
    if p[1] == menor:
        print(f'[{p[0]}]' , end='')
print()
