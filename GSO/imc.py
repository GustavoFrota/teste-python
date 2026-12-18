gso = 'GSO>'

def imc():
   r = 'S'
   while r == 'S':
    try:
        print(f'{gso} Iniciando IMC')
        nome = input(f'{gso} Digite o seu nome: ')
        peso = float(input(f'{gso} Digite o seu peso: ').replace(',', '.'))
        altura = float(input(f'{gso} Digite a sua altura: ').replace(',', '.'))

        if altura <= 0 or peso <= 0:
                print(f'{gso} ERRO: peso e altura devem ser positivos!')
                return

        IMC = peso / (altura**2)

        print(f'{gso} O imc de {nome} é {IMC:.2f}')

        if IMC < 18.5:
            print(f'{gso} Situação: Abaixo do peso.')
        elif IMC < 25:
            print(f'{gso} Situação: Peso normal.')
        elif IMC < 30:
            print(f'{gso} Situação: Sobrepeso.')
        else:
            print(f'{gso} Situação: Obesidade.')
    except ValueError:
        print(f'{gso} ERRO: Digite valores númericos válidos!')

    r = str(input(f'{gso} Gostaria de continuar? [S/N]: ')).upper().strip()[0]

    print(f'{gso} Imc encerrado!')