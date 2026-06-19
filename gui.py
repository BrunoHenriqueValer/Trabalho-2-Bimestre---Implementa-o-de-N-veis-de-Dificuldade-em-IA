import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pygame

from jogo_da_velha import criar_board, faz_movimento, get_input_valido, \
    print_board, verifica_ganhador, verica_movimento

from minimax import movimento_ia, movimento_ia_facil, movimento_ia_medio

pygame.mixer.init()
pygame.mixer.music.load('musica.mp3')
pygame.mixer.music.play()

pygame.font.init()

COR_FUNDO    = (20, 20, 50)      
COR_LINHAS   = (255, 255, 255)
COR_X        = (255, 80,  80)
COR_O        = (80,  200, 255)
COR_UI       = (220, 220, 255)
COR_DESTAQUE = (255, 215, 0)

CELULA = 200   # 600 / 3


def draw_board(win, board):
    # Linhas da grade
    for k in range(1, 3):
        pygame.draw.line(win, COR_LINHAS, (0, k * CELULA), (600, k * CELULA), 4)
        pygame.draw.line(win, COR_LINHAS, (k * CELULA, 0), (k * CELULA, 600), 4)

    # Símbolos — percorre TODAS as 9 células
    font = pygame.font.SysFont('comicsans', 110, bold=True)
    for i in range(3):
        for j in range(3):
            simbolo = board[i][j]
            if simbolo != ' ':
                cor  = COR_X if simbolo == 'X' else COR_O
                surf = font.render(simbolo, True, cor)
                # centraliza dentro da célula
                x = j * CELULA + (CELULA - surf.get_width())  // 2
                y = i * CELULA + (CELULA - surf.get_height()) // 2
                win.blit(surf, (x, y))


def draw_dificuldade(win, dificuldade):
    font = pygame.font.SysFont('comicsans', 22, bold=True)
    surf = font.render(f"Dificuldade: {dificuldade}", True, COR_DESTAQUE)
    pygame.draw.rect(win, (0, 0, 0), (6, 6, surf.get_width() + 12, surf.get_height() + 6), border_radius=6)
    win.blit(surf, (12, 9))


def draw_resultado(win, ganhador):
    overlay = pygame.Surface((600, 600), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 170))
    win.blit(overlay, (0, 0))

    font = pygame.font.SysFont('comicsans', 56, bold=True)
    msg  = "EMPATE!" if ganhador == "EMPATE" else f"{ganhador} VENCEU!"
    cor  = COR_UI   if ganhador == "EMPATE" else (COR_X if ganhador == 'X' else COR_O)
    surf = font.render(msg, True, cor)
    win.blit(surf, (300 - surf.get_width() // 2, 250))

    font2 = pygame.font.SysFont('comicsans', 22)
    sub   = font2.render("Feche a janela para sair", True, COR_UI)
    win.blit(sub, (300 - sub.get_width() // 2, 320))


def tela_selecao(win):
    """Aguarda o jogador pressionar 1, 2 ou 3 e retorna a dificuldade."""
    font_titulo = pygame.font.SysFont('comicsans', 34, bold=True)
    font_opcao  = pygame.font.SysFont('comicsans', 26, bold=True)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return "Facil"
                if event.key == pygame.K_2:
                    return "Medio"
                if event.key == pygame.K_3:
                    return "Dificil"

        win.fill(COR_FUNDO)

        titulo = font_titulo.render("JOGO DA VELHA", True, COR_DESTAQUE)
        win.blit(titulo, (300 - titulo.get_width() // 2, 150))

        linhas = [
            "Escolha a dificuldade:",
            "",
            "[1]  Facil   - IA aleatoria",
            "[2]  Medio   - IA probabilistica",
            "[3]  Dificil - IA imbativel",
        ]
        y = 230
        for linha in linhas:
            cor  = COR_DESTAQUE if linha.startswith("[") else COR_UI
            surf = font_opcao.render(linha, True, cor)
            win.blit(surf, (300 - surf.get_width() // 2, y))
            y += 44

        pygame.display.update()


def redraw(win, board, dificuldade):
    win.fill(COR_FUNDO)
    draw_board(win, board)
    draw_dificuldade(win, dificuldade)


def main():
    win = pygame.display.set_mode((600, 600))
    pygame.display.set_caption("Jogo da Velha")

    # ── Tarefa 4: tela de seleção de dificuldade
    dificuldade = tela_selecao(win)
    if dificuldade is None:
        return

    board   = criar_board()
    jogador = 0
    ganhador = verifica_ganhador(board)

    redraw(win, board, dificuldade)
    pygame.display.update()

    while not ganhador:
        print_board(board)

        if jogador == 0:
            
            jogou = False
            while not jogou:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    elif event.type == pygame.MOUSEBUTTONUP:
                        pos = pygame.mouse.get_pos()
                        i = int(pos[1] // CELULA)   # y → linha
                        j = int(pos[0] // CELULA)   # x → coluna
                        if verica_movimento(board, i, j):
                            faz_movimento(board, i, j, jogador)
                            jogador = (jogador + 1) % 2
                            jogou = True
        else:
            # ── Tarefas 2/3/4: IA conforme dificuldade
            if dificuldade == "Facil":
                movimento_ia_facil(board, jogador)
            elif dificuldade == "Medio":
                movimento_ia_medio(board, jogador)
            else:
                i, j = movimento_ia(board, jogador)
                faz_movimento(board, i, j, jogador)
            jogador = (jogador + 1) % 2

        ganhador = verifica_ganhador(board)
        redraw(win, board, dificuldade)
        pygame.display.update()

    # Tela de resultado
    draw_resultado(win, ganhador)
    pygame.display.update()
    print(f"Resultado: {ganhador}")

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return


main()