import pygame
import random
from classes.Professor import Professor
from classes.PalavraArremessada import PalavraArremessada
from constantes import (LARGURA_TELA, ATAQUE_ESPERA_MIN, ATAQUE_ESPERA_MAX, ATAQUE_AVISO,
    ATAQUE_DURACAO, ATAQUE_INTERVALO_TIRO, ATAQUE_FATOR_VEL)


# professor que aparece no centro do topo durante o desafio e joga palavras proibidas no jogador
# ciclo: "escondido" -> "aviso" (1 s parado) -> "atirando" (7 s) -> "escondido" de novo
class AtaqueProfessor:
    def __init__(self, nome_professor):
        self.professor = Professor(LARGURA_TELA // 2, 0, nome_professor)
        # logo abaixo da barra do HUD (que tem 50 px de altura)
        self.professor.y = 60 + self.professor.imagem.get_height() // 2
        self.fonte = pygame.font.Font(None, 30)
        self.reiniciar()

    # volta pro começo: professor escondido e sorteia quando ele vai aparecer
    def reiniciar(self):
        self.estado = "escondido"
        self.inicio_estado = pygame.time.get_ticks()
        self.espera = random.randint(ATAQUE_ESPERA_MIN, ATAQUE_ESPERA_MAX)
        self.ultimo_tiro = 0

    # empurra os tempos pra frente, para a pausa não contar
    def compensar_pausa(self, duracao):
        self.inicio_estado += duracao
        self.ultimo_tiro += duracao

    # ponto de onde saem as palavras (embaixo do professor)
    def origem_tiro(self):
        rect = self.professor.pegar_reacao()
        return (rect.centerx, rect.bottom)

    # atualiza o ataque e devolve a lista de palavras arremessadas neste frame
    def atualizar(self, tempo_atual, jogador, palavras_proibidas, velocidade):
        novas = []
        tempo_no_estado = tempo_atual - self.inicio_estado

        if self.estado == "escondido":
            if tempo_no_estado >= self.espera:
                self.estado = "aviso"
                self.inicio_estado = tempo_atual

        elif self.estado == "aviso":
            if tempo_no_estado >= ATAQUE_AVISO:
                self.estado = "atirando"
                self.inicio_estado = tempo_atual
                self.ultimo_tiro = tempo_atual - ATAQUE_INTERVALO_TIRO  # o primeiro tiro sai na hora

        elif self.estado == "atirando":
            if tempo_no_estado >= ATAQUE_DURACAO:
                self.reiniciar()
            elif tempo_atual - self.ultimo_tiro >= ATAQUE_INTERVALO_TIRO:
                alvo = pygame.Rect(jogador.pegar_reacao()).center  # onde o jogador está AGORA
                palavra = random.choice(palavras_proibidas)
                novas.append(PalavraArremessada(velocidade * ATAQUE_FATOR_VEL, palavra, self.origem_tiro(), alvo))
                self.ultimo_tiro = tempo_atual

        return novas

    # desenha o professor (e o balão de aviso, se for o caso)
    def desenhar(self, tela):
        if self.estado == "escondido":
            return

        self.professor.desenhar(tela)

        if self.estado == "aviso":
            rect = self.professor.pegar_reacao()
            texto = self.fonte.render("Atenção!", True, (255, 220, 100))
            balao = texto.get_rect(midleft=(rect.right + 20, rect.top + 25)).inflate(20, 14)
            pygame.draw.rect(tela, (20, 20, 40), balao, border_radius=8)
            pygame.draw.rect(tela, (255, 255, 255), balao, 2, border_radius=8)
            tela.blit(texto, texto.get_rect(center=balao.center))