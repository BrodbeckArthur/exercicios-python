velocidade = float(input('Qual a velocidade do carro: '))
if velocidade > 80:
    print('MULTA POR ULTRAPASSAR O LIMITE DE VELOCIDADE de 80kmh')
    multa = 7 * (velocidade - 80)
    print(F'O VALOR É DE DE R${multa}')
print('Tenha um bom dia! Diriga com segurança')
