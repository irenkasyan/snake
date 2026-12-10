import pygame
import sys
import random
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20
COLS, ROWS = WIDTH // CELL_SIZE, HEIGHT // CELL_SIZE
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake")

    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Consolas", 20)
    running = True
    game_over = False
    score = 0    
    snake = [(10, 10), (10, 9), (10, 8)]
    direction = (0, 1) 
    apple = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))  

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
        
        if not game_over:
            head_x, head_y = snake[0]
            new_head = ((head_x + direction[0]) % COLS, (head_y + direction[1]) % ROWS)

            if new_head in snake[:-1] or (new_head == snake[-1] and new_head != apple):
                game_over = True
            else:
                snake.insert(0, new_head)

                if new_head == apple:
                    score += 1
                    while apple in snake:    
                        apple = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
                else:
                    snake.pop() 
            
        screen.fill((0, 0, 0))

        for segment in snake:
            x = segment[0] * CELL_SIZE + CELL_SIZE // 2
            y = segment[1] * CELL_SIZE + CELL_SIZE // 2
            pygame.draw.circle(screen, (0, 210, 0), (x, y), CELL_SIZE // 2)  

        pygame.draw.circle(screen, (255, 0, 0), (apple[0] * CELL_SIZE + CELL_SIZE // 2, apple[1] * CELL_SIZE + CELL_SIZE // 2), CELL_SIZE // 2 - 1)  
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))
        if game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))
            death_font = pygame.font.SysFont("Impact", 60)
            death_text = death_font.render("GAME OVER", True, (255, 0, 0))
            rect = death_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(death_text, rect)
        pygame.display.flip()  
        clock.tick(10)  


if __name__ == "__main__":
    main()