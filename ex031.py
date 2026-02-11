distancia = int(input('Qual a distancia da sua viagem? '))
if distancia > 200:
    print(f'O valor da viagem vai ser R${distancia * 0.45:.2f}')
else:
    print(f'O valor da viagem vai ser R${distancia * 0.5:.2f}')
