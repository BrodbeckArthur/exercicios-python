n = cont = soma = 0
n = int(input('Digite um numero (999 para parar): '))
while n != 999:
    soma += n
    cont += 1
    n = int(input('Digite um numero (999 para parar): '))
print(f'Foram digitados {cont} numeros e a some entre ele é {soma}')
