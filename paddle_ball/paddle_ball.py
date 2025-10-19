import pygame
import asyncio
import platform

# (기존 코드: Pygame 초기화, 변수, setup(), update_loop() 등은 동일)
pygame.init()
WIDTH = 1600
HEIGHT = 1200
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paddle Ball")

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

PADDLE_WIDTH = 140
PADDLE_HEIGHT = 20
paddle_x = WIDTH // 2 - PADDLE_WIDTH // 2
paddle_y = HEIGHT - 40
paddle_speed = 14

BALL_SIZE = 20
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_dx = 5
ball_dy = -5

score = 0
clock = pygame.time.Clock()
FPS = 160

def setup():
    global paddle_x, ball_x, ball_y, ball_dx, ball_dy, score
    paddle_x = WIDTH // 2 - PADDLE_WIDTH // 2
    ball_x = WIDTH // 2
    ball_y = HEIGHT // 2
    ball_dx = 5
    ball_dy = -5
    score = 0

def update_loop():
    global paddle_x, ball_x, ball_y, ball_dx, ball_dy, score
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            return False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle_x > 0:
        paddle_x -= paddle_speed
    if keys[pygame.K_RIGHT] and paddle_x < WIDTH - PADDLE_WIDTH:
        paddle_x += paddle_speed

    ball_x += ball_dx
    ball_y += ball_dy

    if ball_x <= 0 or ball_x >= WIDTH - BALL_SIZE:
        ball_dx *= -1
    if ball_y <= 0:
        ball_dy *= -1
    if ball_y >= HEIGHT:
        ball_x = WIDTH // 2
        ball_y = HEIGHT // 2
        ball_dy *= -1
        score = 0

    if ball_y + BALL_SIZE >= paddle_y and paddle_x <= ball_x <= paddle_x + PADDLE_WIDTH:
        ball_dy *= -1
        score += 1

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, WHITE, (paddle_x, paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT))
    pygame.draw.ellipse(screen, RED , (ball_x, ball_y, BALL_SIZE, BALL_SIZE))
    
    font = pygame.font.Font(None, 36)
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))
    
    pygame.display.flip()
    return True

async def game_loop():
    setup()
    running = True
    while running:
        running = update_loop()
        await asyncio.sleep(1.0 / FPS)

def main():
    """CLI 진입점: 게임 실행"""
    if platform.system() == "Emscripten":
        asyncio.ensure_future(game_loop())
    else:
        asyncio.run(game_loop())

if __name__ == "__main__":
    main()