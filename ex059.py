n1 = int(input('Digite um valor: '))
n2 = int(input('Digite outro valor: '))
menu = 0
while menu != 5:
    print('''Escolha uma operação: 
    [1] Somar
    [2] Multiplicar
    [3] Maior
    [4] Novos números
    [5] Sair do programa''')
    menu = int(input('Qual é sua opção? '))
    if menu == 1:
        print(f'O resultado da some de {n1} + {n2} = {n1 + n2}')
    elif menu == 2:
        print(f'O resultado de {n1} x {n2} = {n1 * n2}')
    elif menu == 3:
        if n1 > n2:
            print(f'O maior entre {n1} e {n2} é {n1}')
        elif n1 < n2:
            print(f'O maior entre {n1} e {n2} é {n2}')
    elif menu == 4:
        print('Informe os números novamente: ')
        n1 = int(input('Primeiro valor: '))
        n2 = int(input('Segundo valor: '))
    elif menu == 5:
        print('Finalizando...')
    else:
        print('Opçõa inválida, tente novamente.')
print('Fim do programa!')
