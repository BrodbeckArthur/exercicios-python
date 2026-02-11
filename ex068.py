from random import randint
v = 0
while True:
    print('=-' * 20)
    print('VAMOS JOGAR PAR OU ÍMPAR')
    print('=-' * 20)
    jogador = int(input('Diga um valor: '))
    computador = randint(0, 11)
    total = jogador + computador
    escolha = str(input('Par ou Ímpar? [P/I]')).upper().strip()[0]
    print(f'Você jogou {jogador} e o computador {computador}. Total de {total}.')
    if escolha == 'P':
        if total % 2 == 0:
            print('VOCÊ VENCEU!')
            v += 1
        else:
            print('VOÊ PERDEU!')
            break
    elif escolha =='I':
        if total % 2 == 1:
            print('VOCÊ VENCEU!')
            v += 1
        else:
            print('VOCÊ PERDEU!')
            break
    print('Vamos jogar novamente!')
print(f'GAME OVER! Você venceu {v} vezes.')
