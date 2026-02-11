l1 = float(input('Qual a medida do primero lado? '))
l2 = float(input('Qual a medida do segundo lado? '))
l3 = float(input('Qual a medida do terceiro lado? '))
if l1 + l2 > l3 and l1 + l3 > l2 and l2 + l3 > l1:
    print('Pode ser formado um triângulo.')
    if l1 == l2 and l2 == l3:
        print('O triângulo é EQUILÁTERO')
    elif l1 == l2 or l2 == l3 or l1 == l3:
        print('O trinângulo é ISÓSCELES')
    else:
        print('O triângulo é ESCALENO')
else:
    print('Os segmentos acima NÃO PODEM FORMAR um triângulo')
