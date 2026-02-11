from random import randint
from time import sleep
print('VAMOS JOGAR')
print('''ESCOLHA
[ 0 ] PEDRA
[ 1 ] PAPEL
[ 2 ] TESOURA''')
escolha = int(input('DIGITE A SUA ESCOLHA: '))
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!!!')
itens = ('Pedra', 'Papel', 'Tesoura')
computador = randint(0, 2)
print('-=' * 20)
print(f'Computador jogou {(itens[computador])}')
print(f'Jogador jogou {(itens[escolha])}')
print('-=' * 20)
if computador == 0: #computador jogou PEDRA
    if escolha == 0:
        print('EMPATE')
    elif escolha == 1:
        print('VENCEU')
    elif escolha == 2:
        print('PERDEU')
    else:
        print('JOGADA INVÁLIDA')
elif computador == 1: #computador jogou PAPEL
    if escolha == 0:
        print('PERDEU')
    elif escolha == 1:
        print('EMPATE')
    elif escolha == 2:
        print('VENCEU')
    else:
        print('JOGADA INVÁLIDA')
elif computador == 2: #computador jogou TESOURA
    if escolha == 0:
        print('VENCEU')
    elif escolha == 1:
        print('PERDEU')
    elif escolha == 2:
        print('EMPATE')
    else:
        print('JOGADA INVÁLIDA')
