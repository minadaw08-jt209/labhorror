import pygame

from core.game import Game
from settings import SCREEN_W, SCREEN_H, FPS


def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
    pygame.display.set_caption("Lab Horror: F-13")

    clock = pygame.time.Clock()
    game = Game(screen)

    running = True

    while running:
        dt = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game.save_score()
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    game.save_score()
                    running = False
                else:
                    game.handle_keydown(event.key)

        game.update(dt)
        game.draw()

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()