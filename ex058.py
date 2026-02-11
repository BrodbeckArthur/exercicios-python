import random
tentativas = 0
n = int(input('Advinhe um numero entre 0 e 10 que o computador escolheu: '))
lista = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
escolhido = random.choice(lista)
print(f'O computador escolheu o numero {escolhido}')
while n != escolhido:
    print('POXA! Voce errou o numero escolhido!')
    n = int(input('Tente novamente: '))
    tentativas += 1
    if n < escolhido:
        print('Mais...')
    elif n > escolhido:
        print('Menos...')
print(f'PARABENS!! Voce acertou o numero escolhido depois de {tentativas} tentativas!')
