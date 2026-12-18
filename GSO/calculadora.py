gso = 'GSO>'

def calculadora():
  r = 'S'
  while r == 'S':
    try:
        print('Iniciando calculadora')
        print(""" 
        SOMA(+)
        SUBTRAÇÃO(-)
        MULTIPLICAÇÃO(*)
        DIVISÃO(/)
        EXPONENCIAÇÃO(**)""")
        n1 = float(input(f'{gso} Digite o primeiro número: ').replace(',', '.'))
        n2 = float(input(f'{gso} Digite o segundo número: ').replace(',', '.'))
        operacao = input(f'{gso} Digite o sinal de operação: ')

        if operacao == '+':
            print(f'{gso} A soma de {n1} + {n2} é {n1+n2:.2f}')
        elif operacao == '-':
            print(f'{gso} A subtração de {n1} - {n2} é {n1-n2:.2f}')
        elif operacao == '*':
            print(f'{gso} A multiplicação de {n1} * {n2} é {n1*n2:.2f}')
        elif operacao == '/':
            if n2 ==0:
                print(f'{gso} ERRO: Impossível dividir por ZERO!')
            else:
                print(f'{gso} A divisão de {n1} / {n2} é {n1/n2:.2f}')
        elif operacao == '**':
            print(f'{gso} A exponenciação de {n1} ** {n2} é {n1**n2:.2f}')
        else:
            print(f'{gso} ERRO: Sinal de Operação inválido')
    except ValueError:
        print(f'{gso} ERRO: Você precisa digitar números válidos')

    r = str(input(f'{gso} Gostaria de continuar? [S/N]: ')).upper().strip()[0]

    print(f'{gso} Calculadora encerrada!')