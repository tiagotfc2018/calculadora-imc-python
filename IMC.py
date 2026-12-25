print('-' * 15, 'IMC - Índice de Massa Corporal', '-' * 15)

for pessoa in range(3):
    nome = input('Nome: ')
    idade = int(input('Idade: '))

    peso = float(input('Digite seu peso: '))
    altura = float(input('Digite sua altura: '))

    imc = peso / (altura * altura)

    print('-' * 15)
    print('Nome:',nome)
    print('Idade:',idade ,'anos')
    print('Peso:',peso ,'Kg')
    print('Altura:',altura, 'm')
    print('Seu IMC é: %2.2f' %imc)

    if imc < 18.5:
       print('Classificação: Abaixo do peso')
    elif imc < 25:
        print('Classificação: Peso normal')
    elif imc < 30:
        print('Classificação: Sobrepeso')
    elif imc < 35:
        print('Classificação: Obesidade Grau 1')
    elif imc < 40:
        print('Classificação: Obesidade Grau 2')
    else:
        print('Classificação: Obesidade Grau 3')
    print('-' * 15)
