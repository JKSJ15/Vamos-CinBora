import random
import pygame
from constantes import LARGURA_TELA, PAREDE_BURACO
from classes.Letras import Letra


# fileira de palavras proibidas lado a lado, com um único buraco para o jogador passar
class Parede:
    def __init__(self, palavras_proibidas, velocidade):
        self.palavras = []
        self.acertou = False   # a parede inteira só tira 1 vida

        # sorteia onde fica o buraco
        inicio_buraco = random.randint(0, LARGURA_TELA - PAREDE_BURACO)
        fim_buraco = inicio_buraco + PAREDE_BURACO

        # lado esquerdo: coloca palavras da beirada do buraco até a borda esquerda
        x = inicio_buraco
        while x > 0:
            letra = Letra(velocidade, random.choice(palavras_proibidas), True)
            x -= letra.largura
            letra.x = x
            self.palavras.append(letra)

        # lado direito: coloca palavras da beirada do buraco até a borda direita
        x = fim_buraco
        while x < LARGURA_TELA:
            letra = Letra(velocidade, random.choice(palavras_proibidas), True)
            letra.x = x
            x += letra.largura
            self.palavras.append(letra)

    # todas as palavras descem juntas
    def mover(self):
        for letra in self.palavras:
            letra.mover()

    def saiu_da_tela(self):
        return self.palavras[0].saiu_da_tela()

    # devolve True só na primeira vez que o jogador encosta na parede
    def acertou_jogador(self, rect_jogador):
        if self.acertou:
            return False
        for letra in self.palavras:
            if letra.pegar_reacao().colliderect(rect_jogador):
                self.acertou = True
                return True
        return False

    def desenhar(self, tela):
        for letra in self.palavras:
            letra.desenhar(tela)
            # borda escura para separar uma palavra da outra
            pygame.draw.rect(tela, (120, 0, 0), letra.pegar_reacao(), 2)