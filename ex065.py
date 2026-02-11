n = 0
parar = ''
cont = soma = maior = menor = 0
while parar != 'N':
    n = int(input('Digite um número: '))
    parar = str(input('Quer continuar(S OU N): ')).upper().strip()[0]
    cont += 1
    soma += n
    if cont == 1:
        maior = menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
print(f'Você digitou {cont} numeros')
print(f'A media dos valores é de {soma / cont }.')
print(f'O maior valor foi {maior} e o menor foi {menor}.')
