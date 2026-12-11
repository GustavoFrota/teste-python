from time import sleep

from calculadora import calculadora
from imc import imc
from total import total
from renda import renda

gso = 'GSO>' # Variável global

def chatbot():
    print('Chatbot iniciado! Digite "sair" para encerrar o programa')
    print("""Programas:
(1)Calcular
(2)imc
(3)total
(4)renda
""")

    while True:
        mensagem = input('Você> ').strip().lower()

        match mensagem:
            case 'sair' | 'cls':
                sleep(1)
                print(f'{gso} Programa encerrado!')
                break

            case 'calcular' | '1':
                sleep(1)
                calculadora()

            case 'imc' | '2':
                sleep(1)
                imc()

            case 'total' | '3':
                sleep(1)
                total()

            case 'renda' | '4':
                sleep(1)
                renda()

            case _:
                print(f'{gso} O Comando "{mensagem}" não é reconhecido!')

chatbot()