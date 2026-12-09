import pygame
import random
from classes.Professor import Professor
from classes.PalavraArremessada import PalavraArremessada
from classes.Laser import Laser
from classes.Parede import Parede
from constantes import (LARGURA_TELA, ALTURA_TELA, ATAQUE_ESPERA_MIN, ATAQUE_ESPERA_MAX, ATAQUE_AVISO,
    ATAQUE_DURACAO, ATAQUE_INTERVALO_TIRO, ATAQUE_FATOR_VEL, LASER_INTERVALO, LASER_POR_ONDA,
    LASER_ESPESSURA, LASER_TEXTOS, PAREDE_INTERVALO, PAREDE_FATOR_VEL,
    ATAQUE_PRIMEIRA_MIN, ATAQUE_PRIMEIRA_MAX)

ALTURA_HUD = 50


# professor que aparece no centro do topo durante o desafio; cada um ataca de um jeito:
#   fase 1 (Stefan): "laser"  -> faixas da tela ficam marcadas e depois viram laser
#   fase 2 (Márcio): "parede" -> fileiras de palavras proibidas com um buraco para passar
#   fase 3 (Nivan):  "tiros"  -> palavras proibidas jogadas na direção do jogador
# ciclo: "escondido" -> "aviso" (1 s parado) -> "atacando" (7 s) -> "escondido" de novo
class AtaqueProfessor:
    def __init__(self, nome_professor, audio=None):
        self.audio = audio
        self.laser_tocando = False
        self.professor = Professor(LARGURA_TELA // 2, 0, nome_professor)
        # logo abaixo da barra do HUD
        self.professor.y = 60 + self.professor.imagem.get_height() // 2
        self.fonte = pygame.font.Font(None, 30)

        if nome_professor == "STEFAN":
            self.tipo = "laser"
            self.intervalo = LASER_INTERVALO
        elif nome_professor == "MARCIO":
            self.tipo = "parede"
            self.intervalo = PAREDE_INTERVALO
        else:
            self.tipo = "tiros"
            self.intervalo = ATAQUE_INTERVALO_TIRO

        self.reiniciar()

    # professor sai de cena e sorteia quando vai aparecer de novo
    def esconder(self):
        self.estado = "escondido"
        self.inicio_estado = pygame.time.get_ticks()
        self.espera = random.randint(ATAQUE_ESPERA_MIN, ATAQUE_ESPERA_MAX)

    # volta tudo pro começo (início do desafio ou reinício)
    def reiniciar(self):
        self.esconder()
        # a primeira aparição é mais cedo, pra ninguém passar de fase sem ver o professor
        self.espera = random.randint(ATAQUE_PRIMEIRA_MIN, ATAQUE_PRIMEIRA_MAX)
        self.ultimo_ataque = 0
        self.lasers = []
        self.paredes = []

    # nas fases 1 e 2, enquanto o professor está na tela, as palavras normais param de cair
    def bloqueia_palavras(self):
        return self.tipo != "tiros" and self.estado != "escondido"

    # empurra os tempos pra frente, para a pausa não contar
    def compensar_pausa(self, duracao):
        self.inicio_estado += duracao
        self.ultimo_ataque += duracao
        for laser in self.lasers:
            laser.compensar_pausa(duracao)

    # ponto de onde saem as palavras dos tiros (embaixo do professor)
    def origem_tiro(self):
        rect = self.professor.pegar_reacao()
        return (rect.centerx, rect.bottom)

    # cria uma onda de lasers que sempre atravessam o jogador, mas sem estar centralizados nele
    def criar_lasers(self, tempo_atual, jogador):

        alvo = pygame.Rect(jogador.pegar_reacao())
        if random.random() < 0.3:
            self.criar_corredor(tempo_atual, jogador)
            return
        
        for i in range(LASER_POR_ONDA):
            texto = random.choice(LASER_TEXTOS)
            if i % 2 == 0:
                # faixa horizontal: qualquer altura em que ela ainda encoste no jogador
                y = random.randint(alvo.top - LASER_ESPESSURA + 1, alvo.bottom - 1)
                y = max(ALTURA_HUD, min(y, ALTURA_TELA - LASER_ESPESSURA))
                rect = pygame.Rect(0, y, LARGURA_TELA, LASER_ESPESSURA)
            else:
                # faixa vertical: qualquer coluna em que ela ainda encoste no jogador
                x = random.randint(alvo.left - LASER_ESPESSURA + 1, alvo.right - 1)
                x = max(0, min(x, LARGURA_TELA - LASER_ESPESSURA))
                rect = pygame.Rect(x, ALTURA_HUD, LASER_ESPESSURA, ALTURA_TELA - ALTURA_HUD)
            self.lasers.append(Laser(rect, texto, tempo_atual))
 
    # inicia e para o som do laser
    def atualizar_som_laser(self, tempo_atual):
        if self.audio is None or self.tipo != "laser":
            return
        laser_ativo = any(laser.ativo(tempo_atual) for laser in self.lasers)
        if laser_ativo and not self.laser_tocando:
            self.audio.laser.play()
            self.laser_tocando = True
        elif not laser_ativo and self.laser_tocando:
            self.audio.laser.stop()
            self.laser_tocando = False

    def criar_corredor(self, tempo_atual, jogador):
        alvo = pygame.Rect(jogador.pegar_reacao())
        folga = 12  # espaço livre acima e abaixo do jogador (menor = mais apertado)

        # laser de cima: termina logo acima da cabeça do jogador (e nunca invade o HUD)
        fim_cima = alvo.top - folga
        topo = max(ALTURA_HUD, fim_cima - LASER_ESPESSURA)
        if fim_cima - topo > 0:
            rect = pygame.Rect(0, topo, LARGURA_TELA, fim_cima - topo)
            self.lasers.append(Laser(rect, random.choice(LASER_TEXTOS), tempo_atual))

        # laser de baixo: começa logo abaixo dos pés do jogador (e nunca sai da tela)
        inicio_baixo = alvo.bottom + folga
        base = min(ALTURA_TELA, inicio_baixo + LASER_ESPESSURA)
        if base - inicio_baixo > 0:
            rect = pygame.Rect(0, inicio_baixo, LARGURA_TELA, base - inicio_baixo)
            self.lasers.append(Laser(rect, random.choice(LASER_TEXTOS), tempo_atual))

    # atualiza o ataque; devolve a lista de palavras arremessadas neste frame (só na fase 3)
    def atualizar(self, tempo_atual, jogador, palavras_proibidas, velocidade):
        novas = []
        tempo_no_estado = tempo_atual - self.inicio_estado

        if self.estado == "escondido":
            if tempo_no_estado >= self.espera:
                self.estado = "aviso"
                self.inicio_estado = tempo_atual

        elif self.estado == "aviso":
            if tempo_no_estado >= ATAQUE_AVISO:
                self.estado = "atacando"
                self.inicio_estado = tempo_atual
                self.ultimo_ataque = tempo_atual - self.intervalo  # o primeiro ataque sai na hora

        elif self.estado == "atacando":
            if tempo_no_estado >= ATAQUE_DURACAO:
                self.esconder()
            elif tempo_atual - self.ultimo_ataque >= self.intervalo:
                self.ultimo_ataque = tempo_atual
                if self.tipo == "tiros":
                    alvo = pygame.Rect(jogador.pegar_reacao()).center  # onde o jogador está AGORA
                    palavra = random.choice(palavras_proibidas)
                    novas.append(PalavraArremessada(velocidade * ATAQUE_FATOR_VEL, palavra, self.origem_tiro(), alvo))
                elif self.tipo == "laser":
                    self.criar_lasers(tempo_atual, jogador)
                else:
                    self.paredes.append(Parede(palavras_proibidas, velocidade * PAREDE_FATOR_VEL))

        # paredes e lasers que já estão na tela terminam o caminho mesmo depois que o professor sai
        for parede in self.paredes[:]:
            parede.mover()
            if parede.saiu_da_tela():
                self.paredes.remove(parede)
        for laser in self.lasers[:]:
            if laser.acabou(tempo_atual):
                self.lasers.remove(laser)

        self.atualizar_som_laser(tempo_atual)
        return novas

    # vê se algum laser ou parede acertou o jogador neste frame
    # devolve "laser", "parede" ou None
    def checar_dano(self, jogador, tempo_atual):
        rect_jogador = pygame.Rect(jogador.pegar_reacao())
        dano = None
        for laser in self.lasers:
            if laser.acertou_jogador(rect_jogador, tempo_atual):
                dano = "laser"
        for parede in self.paredes:
            if parede.acertou_jogador(rect_jogador):
                dano = "parede"
        return dano

    # desenha lasers, paredes, o professor e o balão de aviso
    def desenhar(self, tela, tempo_atual):
        for laser in self.lasers:
            laser.desenhar(tela, tempo_atual)
        for parede in self.paredes:
            parede.desenhar(tela)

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