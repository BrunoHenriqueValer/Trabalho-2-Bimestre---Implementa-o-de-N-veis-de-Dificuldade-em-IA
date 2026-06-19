import random
from jogo_da_velha import branco, token, verifica_ganhador, faz_movimento

score = {
    "EMPATE": 0,
    "X": 1,
    "O": -1
}

#função de posições
def get_posicoes(board):
    posicoes = []

    for i in range(3):
        for j in range(3):
            if (board[i][j] == branco):
                posicoes.append([i, j])
    
    return posicoes

#função de movimento da I.A.
def movimento_ia(board, jogador):
    possibilidades = get_posicoes(board)
    melhor_valor = None
    melhor_movimento = None

    for possibilidade in possibilidades:
        board[possibilidade[0]][possibilidade[1]] = token[jogador]
        valor = minimax(board, jogador)
        board[possibilidade[0]][possibilidade[1]] = branco

        if melhor_valor is None:
            melhor_valor = valor
            melhor_movimento = possibilidade
        elif jogador == 0:
            if (valor > melhor_valor):
                melhor_valor = valor
                melhor_movimento = possibilidade
        elif jogador == 1:
            if (valor < melhor_valor):
                melhor_valor = valor
                melhor_movimento = possibilidade

    return melhor_movimento[0], melhor_movimento[1]

def minimax(board, jogador):
    ganhador = verifica_ganhador(board)

    if (ganhador):
        return score[ganhador]
    
    jogador = (jogador + 1) % 2

    possibilidades = get_posicoes(board)
    melhor_valor = None

    for possibilidade in possibilidades:
        board[possibilidade[0]][possibilidade[1]] = token[jogador]
        valor = minimax(board, jogador)
        board[possibilidade[0]][possibilidade[1]] = branco
        
        if melhor_valor is None:
            melhor_valor = valor
        elif jogador == 0:
            if (valor > melhor_valor):
                melhor_valor = valor
        elif jogador == 1:
            if (valor < melhor_valor):
                melhor_valor = valor
    
    return melhor_valor

# Tarefa 2: IA Fácil - movimento completamente aleatório
def movimento_ia_facil(board, jogador):
    posicoes_vazias = get_posicoes(board)
    escolha = random.choice(posicoes_vazias)
    faz_movimento(board, escolha[0], escolha[1], jogador)

# Tarefa 3: IA Média - 50% aleatório, 50% Minimax
def movimento_ia_medio(board, jogador):
    chance = random.random()
    if chance < 0.5:
        # Usa o Minimax (jogada perfeita)
        i, j = movimento_ia(board, jogador)
        faz_movimento(board, i, j, jogador)
    else:
        # Usa jogada aleatória
        movimento_ia_facil(board, jogador)