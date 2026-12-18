gso = 'GSO>'

def renda():
    r = 'S'
    while r == 'S':
        print(f'{gso} Iniciando organizador de renda')
        try:
            salario = float(input(f'{gso} Digite o seu salário: R$').replace(',','.'))

            if salario <= 0:
                print(f'{gso} Digite um salário maior que zero!')
                return

            distribuicao = {
                'Gastos Essenciais': 0.50,
                'Sonho de Consumo': 0.20,
                'Lazer': 0.10,
                'Reserva': 0.10,
                'Investimento': 0.10
            }
            print("RENDA ORGANIZADA")

            print('-'*40)

            for categoria, percentual in distribuicao.items():
                valor = salario * percentual
                print(f'{gso} {valor:.2f} --> {categoria}')

                print('-'*40)
        except ValueError:
            print(f'{gso} Digite apenas números')

        r = str(input(f'{gso} Gostaria de continuar? [S/N]: ')).upper().strip()[0]

    print(f'{gso} Organizador de renda encerrado!')
