print ('='*30)
print ('BANCO WS'.center(30))
print ('='*30)
valor = int(input('Que valor você quer sacar? R$'))
cedulas = [50, 20, 10, 1]
i = 0
for item in cedulas:
    qntd = valor//item
    if qntd > 0:
        print (f'Total de {qntd} cedulas de R${item}')
    valor -= qntd*item
    if valor == 0:
        break

print ('='*30)
print ('Volte sempre ao BANCO WS! Tenha um bom dia!')