l1 = float(input('Qual tamanho do primeiro lado? '))
l2 = float(input('Qual tamanho do segundo lado? '))
l3 = float(input('Qual tamanho do terceiro lado? '))
if l1 + l2 > l3 and l1 + l3 > l2 and l2 + l3 > l1:
    print('Pode se formar um triangulo')
else:
    print('Não pode formar um triangulo')
