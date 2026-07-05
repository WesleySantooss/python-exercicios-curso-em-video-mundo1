print ('-'*30)
print ('LOJA SUPER BARATÃO'.center(30))
print ('-'*30)

menor = nome = str(input('Nome do Produto: '))
menorpreco = total = preco = float(input('Preço: R$'))
valoralto = 0

cont = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
while cont not in 'SN':
    cont = str(input('Quer continuar? [S/N] ')).strip().upper()[0]

while cont == 'S':
    nome = str(input('Nome do Produto: '))
    preco = float(input('Preço: R$'))
    if preco < menorpreco:
        menorpreco = preco
        menor = nome
    if preco > 1000:
        valoralto += 1
    total += preco

    cont = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    while cont not in 'SN':
        cont = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
print ('-'*11 + 'FIM DO PROGRAMA'.center(17) + '-'*11)
print (f'O total da compra foi R${total:.2f}')
print (f'Temos {valoralto} produtos custando mais de R$1000.00')
print (f'O produto mais barato foi {menor} que custa R${menorpreco:.2f}')