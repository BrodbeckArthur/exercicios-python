import random
n = int(input('Adivinhe um numero inteiro de 0 a 5: '))
lista = [0, 1, 2, 3, 4, 5]
escolhido = random.choice(lista)
print(f'O computador escolheu o numero {escolhido}')
if n == escolhido:
    print('PARABENS!! Voce acertou o numero escolhido!')
else:
    print('POXA! Voce errou o numero escolhido!')
