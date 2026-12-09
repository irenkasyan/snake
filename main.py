import pygame
import sys
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20
COLS, ROWS = WIDTH // CELL_SIZE, HEIGHT // CELL_SIZE
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake")

    clock = pygame.time.Clock()
    running = True
    snake = [(10, 10), (10, 9), (10, 8)]
    direction = (0, 1)  # Initial direction: moving down
    # head_x, head_y = WIDTH // 2, HEIGHT // 2
    # speed = 4
    # radius = 10
    # velocity_x, velocity_y = speed, 0

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0,1):
                    direction = (0, -1) 
                elif event.key == pygame.K_DOWN and direction != (0,-1):
                    direction = (0, 1)
                elif event.key == pygame.K_LEFT and direction != (1,0):
                    direction = (-1, 0)
                elif event.key == pygame.K_RIGHT and direction != (-1,0):
                    direction = (1, 0)
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])

        if not (0 <= new_head[0] < COLS and 0 <= new_head[1] < ROWS):
            running = False
        else:
            snake.insert(0, new_head)
            snake.pop() 

        screen.fill((0, 0, 0))

        for segment in snake:
            x = segment[0] * CELL_SIZE + CELL_SIZE // 2
            y = segment[1] * CELL_SIZE + CELL_SIZE // 2
            pygame.draw.circle(screen, (255, 20, 147), (x, y), CELL_SIZE // 2 - 1)  # Draw the snake segment
        pygame.display.flip()  
        clock.tick(10)  # Limit the frame rate to 60 FPS


if __name__ == "__main__":
    main()