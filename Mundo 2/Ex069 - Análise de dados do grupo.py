cont = 'S'
maiores = homem = mulher = 0 
while cont == 'S':
    print ('-'*30)
    print ('CADASTRE UMA PESSOA'.center(30))
    print ('-'*30)
    idade = int(input('Idade: '))
    while idade < 0:
        print ('IDADE INVÁLIDA!')
        idade = int(input('Idade: '))
    if idade >= 18:
        maiores += 1
    sexo = str(input('Sexo: [M/F] ')).strip().upper()[0]
    while sexo not in 'MF':
        print ('SEXO INVÁLIDO!')
        sexo = str(input('Sexo: [M/F] ')).strip().upper()[0]
    if sexo == 'M':
        homem += 1
    if sexo == 'F' and idade < 20:
        mulher += 1
    print ('-'*30)
    cont = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    while cont not in 'SN':
        print ('CARACTERE INVÁLIDO!')
        cont = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
print (f'Total de pessoas com mais de 18 anos: {maiores}')
print (f'Ao todo temos {homem} homens cadastrados')
print (f'E temos {mulher} mulheres com menos de 20 anos')