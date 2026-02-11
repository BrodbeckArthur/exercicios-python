lista = []
s = 1
while True:
    n = int(input('Digite um valor: '))
    lista.append(n)
    r = str(input('Quer continuar?[S ou N] '))
    if r in 'Nn':
        break
    s += 1
print(f'Foram digitados {s} numeros')
print('-=' * 15)
lista.sort(reverse=True)
print(f'A lista em ordem decrescente: {lista}')
print('-=' * 15)
if 5 in lista:
    print('O valor 5 faz parte da lista.')
else:
    print('O valor 5 não faz parte da lista.')
print('-=' * 15)
