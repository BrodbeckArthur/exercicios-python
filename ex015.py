km = float(input('Quantos km foram rodados? '))
dias = int(input('Foi alugado por quantos dias? '))
vkm = km * 0.15
vdias = dias * 60
print(f'O total a pagar é de R${vkm + vdias:.2f}')
