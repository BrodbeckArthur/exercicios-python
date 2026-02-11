lista = []
listaP = []
listaI = []
while True:
    n = (int(input('Digite um valor: ')))
    lista.append(n)
    if n % 2 == 0:
        listaP.append(n)
    if n % 2 != 0:
        listaI.append(n)
    r = str(input('Quer continuar?[S ou N] '))
    if r in 'Nn':
        break
print(f'A lista completa é {lista}')
print(f'A lista de pares é {listaP}')
print(f'A lista de impares é {listaI}')
