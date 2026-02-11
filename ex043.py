peso = float(input('Qual seu peso? (KG) '))
altura = float(input('Qual sua altura? (m) '))
imc = peso / (altura * altura)
if imc < 18.5:
    print(f'IMC {imc:.2f}: ABAIXO DO PESO')
elif imc <= 25:
    print(f'IMC {imc:.2f}: PESO IDEAL')
elif imc <= 30:
    print(f'IMC {imc:.2f}: SOBREPESO')
elif imc <= 40:
    print(f'IMC {imc:.2f}: OBESIDADE')
else:
    print(f'IMC {imc:.2f}: OBSIDADE MÓRBIDA')
