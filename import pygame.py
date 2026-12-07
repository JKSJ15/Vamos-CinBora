import pygame
import sys


class Treinador35AnosOculos(pygame.sprite.Sprite):
    PALETTE = {
        ".": None,              # Transparente
        "K": (24, 24, 24),      # Contorno escuro / Pupilas
        "H": (92, 58, 38),      # Cabelo castanho cacheado
        "D": (54, 34, 22),      # Sombra/textura dos cachos
        "M": (124, 80, 52),     # Brilho suave nos cachos
        "S": (248, 200, 152),   # Pele principal
        "J": (224, 172, 128),   # Sombra facial / Nariz / Queixo
        "G": (52, 56, 68),      # Armação fina dos óculos
        "L": (228, 244, 255),   # Lente transparente com leve reflexo
        "W": (248, 248, 252),   # Branco dos olhos / Detalhe do tênis
        "T": (38, 40, 46),      # Camisa polo preta
        "E": (58, 62, 72),      # Sombra/dobra da camisa polo
        "C": (86, 90, 102),     # Gola e botões da polo
        "P": (28, 30, 36),      # Calça preta comprida
        "B": (48, 52, 60),      # Costura/dobra da calça preta
        "R": (200, 44, 44),     # Tênis vermelho
    }

    # Matriz de alta definição (32x48): óculos com aro fino, lentes claras e proporções FireRed
    SPRITE_DATA = [
        "........KKKK..KKKK..KKKK........",
        "......KKHHHHKKHHHHKKHHHHKK......",
        ".....KHHDDDDHHHHHHHHDDDDHHK.....",
        "....KHHMHHHHDDDDDDDDHHHHMHHK....",
        "...KHHHDHHHHHDDDDDDHHHHHDHHHK...",
        "..KHHHHMDDDDHHHHHHHHDDDDMHHHHK..",
        "..KHHDDDDHHHHHHHHHHHHHHDDDDHHK..",
        ".KHHMHHHHDDDDHHHHHHHHDDDDHHHHMK.",
        ".KHHDDDDHSSSSSSSSSSSSSSSHDDDDHK.",
        ".KHHDHHHSSSSSSSSSSSSSSSSSHHHDHK.",
        ".KHHMHHSSSSSSSSSSSSSSSSSSSHHMHK.",
        "..KHHDHSSDDDDDSSSSSDDDDDSSHDDK..",
        "..KHHSHSSSSSSSSSSSSSSSSSSSHSHK..",
        "...KSSHGGGGGGGSSSSSGGGGGGGHSSK..",
        "...KGSGLLWKKLLGGGGGLWKKLLGKKGK..",
        "....KSGLLWKKLLSSSSSLLWKKLLGSK...",
        "....KSGGGGGGGGSSSSSGGGGGGGGSK...",
        ".....KSSSSSSSSSSJSSSSSSSSSSK....",
        ".....KSSSSSSSSSJJSSSSSSSSSSK....",
        "......KSSSSSSSSSSSSSSSSSSSK.....",
        "......KSSSSSSSJJJJJSSSSSSSK.....",
        ".......KKSSSSSSSSSSSSSSSKK......",
        ".........KKKKKKKKKKKKKKK........",
        "......KKKKKTTTTCCCTTTTTKKKK.....",
        "....KKTTTTTTTECCCCCTTTTTTTTKK...",
        "...KTTTTTTTTTEEECEETTTTTTTTTTK..",
        "..KTTTTTTTTTTTEECETTTTTTTTTTTTK.",
        "..KTTTTKTTTTTTTECTTTTTTTKTTTTTK.",
        ".KTTTTTKTTTTTTTTCTTTTTTTKTTTTTTK",
        ".KSSSSSKTTTTTTTTCTTTTTTTKSSSSSSK",
        ".KSSSSSKTTTTTTTTTTTTTTTTKSSSSSSK",
        ".KSSSSSKTTTTTTTTTTTTTTTTKSSSSSSK",
        ".KSSSSSKTTTTTTTTTTTTTTTTKSSSSSSK",
        ".KSSSSSKTTTTTTTTTTTTTTTTKSSSSSSK",
        "..KKKKK.KKKKKKKKKKKKKKKK.KKKKK..",
        "........KPPPPPPBBPPPPPPK........",
        "........KPPPPPPBBPPPPPPK........",
        "........KPPPPPPKKPPPPPPK........",
        "........KPPPPPPKKPPPPPPK........",
        "........KPPPPPPKKPPPPPPK........",
        "........KPPPPPPKKPPPPPPK........",
        "........KPPPPPPKKPPPPPPK........",
        "........KPPPPPPKKPPPPPPK........",
        "........KRRRRRRKKRRRRRRK........",
        ".......KWWWRRRRKKRRRRWWWK.......",
        ".......KWWWWWWWKKWWWWWWWK.......",
        ".......KKKKKKKK..KKKKKKKK.......",
        "................................",
    ]

    def __init__(self, x, y, scale=2, speed=3):
        super().__init__()
        h = len(self.SPRITE_DATA)
        w = len(self.SPRITE_DATA[0])
        self.speed = speed

        surf = pygame.Surface((w, h), pygame.SRCALPHA)
        for row_idx, row in enumerate(self.SPRITE_DATA):
            for col_idx, char in enumerate(row):
                color = self.PALETTE.get(char)
                if color:
                    surf.set_at((col_idx, row_idx), color)

        self.image_right = pygame.transform.scale(surf, (w * scale, h * scale))
        self.image_left = pygame.transform.flip(self.image_right, True, False)
        self.image = self.image_right
        self.rect = self.image.get_rect(center=(x, y))

    def update(self, keys=None, screen_w=None, screen_h=None):
        if keys is None:
            keys = pygame.key.get_pressed()
        if screen_w is None or screen_h is None:
            surface = pygame.display.get_surface()
            if surface:
                screen_w, screen_h = surface.get_size()

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
            self.image = self.image_left
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
            self.image = self.image_right
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed

        if screen_w and screen_h:
            self.rect.clamp_ip(pygame.Rect(0, 0, screen_w, screen_h))


def main():
    pygame.init()
    screen = pygame.display.set_mode((480, 320))
    pygame.display.set_caption("Personagem 35 Anos - Óculos 32x48")
    clock = pygame.time.Clock()

    jogador = Treinador35AnosOculos(240, 160)
    grupo = pygame.sprite.Group(jogador)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        grupo.update()
        screen.fill((120, 200, 104))
        grupo.draw(screen)
        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()