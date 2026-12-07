import pygame
from constantes import LASER_AVISO, LASER_ATIVO


# faixa da tela que primeiro fica marcada em vermelho transparente (aviso)
# e depois vira um laser que tira vida de quem estiver nela
class Laser:
    def __init__(self, rect, texto, tempo_atual):
        self.rect = rect
        self.inicio = tempo_atual
        self.acertou = False   # cada laser só tira 1 vida, mesmo se o jogador continuar nele
        self.horizontal = rect.width > rect.height

        # camada vermelha transparente usada no aviso
        self.marca = pygame.Surface(rect.size, pygame.SRCALPHA)
        self.marca.fill((255, 0, 0, 70))

        # texto do erro escrito no laser (deitado se o laser for vertical)
        fonte = pygame.font.Font(None, 40)
        self.imagem_texto = fonte.render(texto, True, (120, 0, 0))
        if not self.horizontal:
            self.imagem_texto = pygame.transform.rotate(self.imagem_texto, 90)

    # empurra o tempo pra frente, para a pausa não contar
    def compensar_pausa(self, duracao):
        self.inicio += duracao

    # o laser está ligado (já passou o aviso e ainda não acabou)
    def ativo(self, tempo_atual):
        passado = tempo_atual - self.inicio
        return LASER_AVISO <= passado < LASER_AVISO + LASER_ATIVO

    def acabou(self, tempo_atual):
        return tempo_atual - self.inicio >= LASER_AVISO + LASER_ATIVO

    # devolve True só no momento em que o laser acerta o jogador (uma vez)
    def acertou_jogador(self, rect_jogador, tempo_atual):
        if self.ativo(tempo_atual) and not self.acertou and self.rect.colliderect(rect_jogador):
            self.acertou = True
            return True
        return False

    def desenhar(self, tela, tempo_atual):
        if self.acabou(tempo_atual):
            return

        if self.ativo(tempo_atual):
            # laser ligado: vermelho forte com o miolo claro e o texto do erro
            pygame.draw.rect(tela, (230, 30, 30), self.rect)
            if self.horizontal:
                miolo = self.rect.inflate(0, -self.rect.height // 2)
            else:
                miolo = self.rect.inflate(-self.rect.width // 2, 0)
            pygame.draw.rect(tela, (255, 200, 200), miolo)
            tela.blit(self.imagem_texto, self.imagem_texto.get_rect(center=self.rect.center))
        else:
            # aviso: só a marca transparente com uma borda
            tela.blit(self.marca, self.rect)
            pygame.draw.rect(tela, (255, 60, 60), self.rect, 2)