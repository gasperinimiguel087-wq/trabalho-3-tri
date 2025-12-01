import random

class GeradorTabuleiro:  # Gera tabuleiros de Sudoku válidos; oferece métodos para criar gabarito e esconder números
    def __init__(self):
        self.base = 3
        self.lado = self.base * self.base

    def pattern(self, linha, coluna):  # Padrão matemático usado para posicionar números sem conflito em linhas/colunas/blocos
        return (self.base * (linha % self.base) + linha // self.base + coluna) % self.lado

    def embaralhar(self, sequencia):  # Embaralha e retorna uma nova sequência aleatória
        return random.sample(sequencia, len(sequencia))

    def gerar_gabarito(self):  # Gera e retorna um tabuleiro completo (gabarito) usando permutações válidas
        linhas = [
            grupo * self.base + linha
            for grupo in self.embaralhar(range(self.base))
            for linha in self.embaralhar(range(self.base))
        ]

        colunas = [
            grupo * self.base + coluna
            for grupo in self.embaralhar(range(self.base))
            for coluna in self.embaralhar(range(self.base))
        ]

        numeros = self.embaralhar(range(1, self.lado + 1))

        return [
            [numeros[self.pattern(l, c)] for c in colunas]
            for l in linhas
        ]

    def esconder_numeros(self, gabarito, quantidade):  # Cria o tabuleiro inicial preenchendo aleatoriamente 'quantidade' células do gabarito
        tabuleiro = [[' ' for _ in range(9)] for _ in range(9)]
        preenchidos = 0

        while preenchidos < quantidade:
            y = random.randint(0, 8)
            x = random.randint(0, 8)
            if tabuleiro[y][x] == ' ':
                tabuleiro[y][x] = str(gabarito[y][x])
                preenchidos += 1

        return tabuleiro