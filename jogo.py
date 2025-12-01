class Jogo:
    def __init__(self, jogo, gabarito):
        self.jogo = jogo
        self.gabarito = gabarito

        self.VERMELHO = '\033[91m'
        self.RESET = '\033[0m'
        self.fixas = self._obter_posicoes_fixas()
        self.corretas = set()

    def _obter_posicoes_fixas(self):
        fixas = set()
        for l in range(9):
            for c in range(9):
                if isinstance(self.jogo[l][c], str) and self.jogo[l][c] != ' ':
                    fixas.add((l, c))
        return fixas

    def mostrar(self):
        plano = [item for linha in self.jogo for item in linha]
        print(self._formatar_tabuleiro(plano))
 
    def _formatar_tabuleiro(self, c):
        return f"""
________________________________________
| {c[0]} | {c[1]} | {c[2]} || {c[3]} | {c[4]} | {c[5]} || {c[6]} | {c[7]} | {c[8]} |
________________________________________
| {c[9]} | {c[10]} | {c[11]} || {c[12]} | {c[13]} | {c[14]} || {c[15]} | {c[16]} | {c[17]} |
________________________________________
| {c[18]} | {c[19]} | {c[20]} || {c[21]} | {c[22]} | {c[23]} || {c[24]} | {c[25]} | {c[26]} |
________________________________________
________________________________________
| {c[27]} | {c[28]} | {c[29]} || {c[30]} | {c[31]} | {c[32]} || {c[33]} | {c[34]} | {c[35]} |
________________________________________
| {c[36]} | {c[37]} | {c[38]} || {c[39]} | {c[40]} | {c[41]} || {c[42]} | {c[43]} | {c[44]} |
________________________________________
| {c[45]} | {c[46]} | {c[47]} || {c[48]} | {c[49]} | {c[50]} || {c[51]} | {c[52]} | {c[53]} |
________________________________________
________________________________________
| {c[54]} | {c[55]} | {c[56]} || {c[57]} | {c[58]} | {c[59]} || {c[60]} | {c[61]} | {c[62]} |
________________________________________
| {c[63]} | {c[64]} | {c[65]} || {c[66]} | {c[67]} | {c[68]} || {c[69]} | {c[70]} | {c[71]} |
________________________________________
| {c[72]} | {c[73]} | {c[74]} || {c[75]} | {c[76]} | {c[77]} || {c[78]} | {c[79]} | {c[80]} |
________________________________________
"""

    def jogar(self):
        while True:
            self.mostrar()
            l, c = self._ler_posicao()

            if (l, c) in self.fixas:
                print("posição já correta")
                continue

            if (l, c) in self.corretas:
                print("posição já correta.")
                continue

            n = self._ler_numero()

            if self.gabarito[l][c] == n:
                self.jogo[l][c] = str(n)
                self.corretas.add((l, c))
                print("Acertou!")
            else:
                self.jogo[l][c] = f"{self.VERMELHO}{n}{self.RESET}"
                print("Errado.")

            if self._finalizado():
                self.mostrar()
                print("Parabéns!")
                break

    def _ler_posicao(self):
        while True:
            try:
                l = int(input("Linha (1-9): ")) - 1
                c = int(input("Coluna (1-9): ")) - 1
                if 0 <= l <= 8 and 0 <= c <= 8:
                    return l, c
                print("Numero invalido. Tente novamente.")
            except ValueError:
                print("Digite apenas números.")

    def _ler_numero(self):
        while True:
            try:
                n = int(input("Número (1-9): "))
                if 1 <= n <= 9:
                    return n
                print("Numero invalido. Tente novamente.")
            except ValueError:
                print("Digite apenas números.")

    def _finalizado(self):
        return all(
            self.jogo[l][c] != ' '
            for l in range(9)
            for c in range(9)
        )
