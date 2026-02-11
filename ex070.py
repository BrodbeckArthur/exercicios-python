totgasto = tot1000 = menor = cont = 0
barato = ''
while True:
    print('=' * 20)
    print('Cadastrando produtos')
    print('=' * 20)
    nome = str(input('Nome do produto: '))
    preco = float(input('Qual valor?R$ '))
    print('=' * 20)
    cont += 1
    totgasto += preco
    if cont == 1:
        menor =preco
        barato = nome
    else:
        if preco < menor:
            menor = preco
            barato = nome
    if preco > 1000:
        tot1000 += 1
    c = str(input('Quer continuar?(S/N) ')).upper().strip()[0]
    if c == 'N':
        break
print('=' * 20)
print(f'''a)O total de gastos foi de R${totgasto}
b){tot1000} produto(s) custam mais de R$1.000
c)O produto mais barato foi {barato} no valor de R${menor:2.f}''')
