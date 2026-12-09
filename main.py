import pygame
import sys
WIDTH, HEIGHT = 600, 600
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake")

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))  # Fill the screen with black
        pygame.display.flip()  # Update the display
        clock.tick(60)  # Limit the frame rate to 60 FPS






if __name__ == "__main__":
    main()