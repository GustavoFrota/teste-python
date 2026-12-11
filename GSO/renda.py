gso = 'GSO>'

def renda():
    salario = float(input(f'{gso} Digite o seu salário: R$').replace(',','.'))

    print('-'*32)
    print(f'{gso} {salario*0.50} --> Gastos Essenciais')
    print('-'*32)
    print(f'{gso} {salario*0.20} --> Sonho de Consumo')
    print('-'*32)
    print(f'{gso} {salario*0.10} --> Lazer')
    print('-'*32)
    print(f'{gso} {salario*0.10} --> Reserva')
    print('-'*32)
    print(f'{gso} {salario*0.10} --> Investimento')

