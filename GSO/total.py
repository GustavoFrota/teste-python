gso = 'GSO>'

def total():
    r = 'S'
    while r == 'S':
        print(f'{gso} Iniciando soma de capital')

        grupo = []

        for c in range(1, 5):
            while True:
                try:
                    saldos = float(input(f'{gso} Digite o {c}ª valor: R$').replace(',', '.'))
                    grupo.append(saldos)
                    break
                except ValueError:
                    print(f'{gso} Erro! Digite apenas valores numéricos.')

            resultado = sum(grupo)
            print(f'{gso} O saldo total de todas as suas contas é: R$ {resultado:.2f}')

        r = str(input(f'{gso} Gostaria de continuar? [S/N]: ')).upper().strip()[0]

    print(f'{gso} Soma de capital encerrado!') 