from time import sleep

def calcular():
    while True:
        try:
            saldo = float(input("Digite o seu saldo: R$").replace(',','.'))
            break
        except ValueError:
            print("ERRO! Digite apenas números")
    print('CALCULANDO RENDA...')
    sleep(3)

    distribuicao = {
        'Gastos essenciais': 0.50,
        'Sonho de consumo': 0.20,
        'Lazer': 0.10,
        'Reserva': 0.10,
        'Investimento': 0.10
    }
    print("RENDA ORGANIZADA")

    print('=' * 40)

    for categotia, porcentagem in distribuicao.items():
        valor = saldo * porcentagem
        print(f'{valor:.2f} ---> {categotia}')

        print('=' * 40)
        
calcular()