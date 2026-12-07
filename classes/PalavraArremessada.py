import pygame
from constantes import LARGURA_TELA, ALTURA_TELA
from classes.Letras import Letra


# palavra proibida que o professor joga na direção do jogador
# (a direção é calculada uma vez só, no momento do arremesso: ela vai reto, não persegue)
class PalavraArremessada(Letra):
    def __init__(self, velocidade, texto, origem, alvo):
        super().__init__(velocidade, texto, True)

        # começa centralizada no ponto de onde o professor joga
        self.x = origem[0] - self.largura // 2
        self.y = origem[1] - self.altura // 2

        # direção: do professor até onde o jogador estava no momento do tiro
        direcao = pygame.math.Vector2(alvo[0] - origem[0], alvo[1] - origem[1])
        if direcao.length() == 0:
            direcao = pygame.math.Vector2(0, 1)  # se estiverem no mesmo ponto, joga pra baixo
        direcao = direcao.normalize()
        self.dir_x = direcao.x
        self.dir_y = direcao.y

    # anda na diagonal, sempre na mesma direção
    def mover(self):
        self.x += self.dir_x * self.velocidade
        self.y += self.dir_y * self.velocidade

    # some quando sair por qualquer lado da tela
    def saiu_da_tela(self):
        return (self.y > ALTURA_TELA or self.y < -self.altura
                or self.x > LARGURA_TELA or self.x < -self.largura)