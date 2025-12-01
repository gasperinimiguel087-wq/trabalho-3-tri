from gerador_tabuleiro import GeradorTabuleiro  
from jogo import Jogo

def dificuldade():
    dificuldade = input('''Dificuldades:
Mamão com Açúcar - 1;
Super Fácil - 2;
Fácil - 3;
Médio - 4;
Difícil - 5;
Super Difícil - 6;
Infernal - 7.

Qual é a sua escolha? ''')

    while dificuldade not in ['1', '2', '3', '4', '5', '6', '7']:
        print('Opção Inválida. Tente de novo.')
        dificuldade = input('''
Dificuldades:
Mamão com Açúcar - 1;
Super Fácil - 2;
Fácil - 3;
Médio - 4;
Difícil - 5;
Super Difícil - 6;
Infernal - 7.

Qual é a sua escolha? ''')

    if dificuldade == '1':
        dif = 70
    elif dificuldade == '2':
        dif = 60
    elif dificuldade == '3':
        dif = 50
    elif dificuldade == '4':
        dif = 40
    elif dificuldade == '5':
        dif = 30
    elif dificuldade == '6':
        dif = 20
    elif dificuldade == '7':
        dif = 10
    return dif



def inicio():
    while True: 
        quantidade = dificuldade()

        gerador = GeradorTabuleiro()
        gabarito = gerador.gerar_gabarito()
        tabuleiro_inicial = gerador.esconder_numeros(gabarito, quantidade)

        jogo = Jogo(tabuleiro_inicial, gabarito)
        jogo.jogar()

        if input("Jogar novamente? (S/N): ").upper() != 'S':
            break


if __name__ == "__main__":
    inicio()
