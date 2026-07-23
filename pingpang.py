import pygame
import sys
import random
pygame.init() #初始化pygame
WIDTH, HEIGHT = 800, 500
FPS = 60
WHITE = (255,255,255)                                                               #颜色
BLACK = (0, 0, 0)
RED = (255, 50, 50)
BLUE = (50, 50, 255)
PADDLE_WIDTH, PADDLE_HEIGHT = 15, 90
PADDLE_SPEED = 7
BALL_SIZE = 15
BALL_SPEED_X = 5
BALL_SPEED_Y = 5                                                                    # 球拍速度
screen = pygame.display.set_mode((WIDTH, HEIGHT))                                   # 窗口
pygame.display.set_caption("Ping Pong")
clock = pygame.time.Clock()
font = pygame.font.Font(None,50)                                       # 字体
left_paddle = pygame.Rect(30, HEIGHT//2 - PADDLE_HEIGHT//2,
                          PADDLE_WIDTH, PADDLE_HEIGHT)                              # 左球拍
right_paddle = pygame.Rect(WIDTH - 30 - PADDLE_WIDTH, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)  # 右球拍
ball = pygame.Rect(WIDTH//2 - BALL_SIZE//2, HEIGHT//2 - BALL_SIZE//2, BALL_SIZE, BALL_SIZE)
ball_speed_x = BALL_SPEED_X * random.choice((1,-1))                                 # 随机初始的方向
ball_speed_y = BALL_SPEED_Y * random.choice((1,-1))
left_score = 0
right_score = 0                                                                     # 分数


def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.center = (WIDTH // 2, HEIGHT // 2)
    ball_speed_x = BALL_SPEED_X * random.choice((1, -1))
    ball_speed_y = BALL_SPEED_Y * random.choice((1, -1))  # 重置球的位置，方向


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        left_paddle.y -= PADDLE_SPEED
    if keys[pygame.K_DOWN]:
        left_paddle.y += PADDLE_SPEED
    if not keys[pygame.K_UP] and not keys[pygame.K_DOWN]:
        if pygame.mouse.get_focused():  # 鼠标在窗口内
            mouse_y = pygame.mouse.get_pos()[1]
            left_paddle.centery = mouse_y
    if left_paddle.top < 0:  # 限制左球边界
        left_paddle.top = 0
    if left_paddle.bottom > HEIGHT:
        left_paddle.bottom = HEIGHT
    if right_paddle.centery < ball.centery:
        right_paddle.y += min(PADDLE_SPEED, ball.centery - right_paddle.centery)
    elif right_paddle.centery > ball.centery:
        right_paddle.y -= min(PADDLE_SPEED, right_paddle.centery - ball.centery)
    if right_paddle.top < 0:  # 限制右球边界
        right_paddle.top = 0
    if right_paddle.bottom > HEIGHT:
        i = right_paddle.bottom = HEIGHT
    ball.x += ball_speed_x
    ball.y += ball_speed_y  # 移动球
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y = -ball_speed_y  # 上下球反弹
    if ball_speed_x < 0:
          if ball.colliderect(left_paddle):
                ball.left = left_paddle.right
                ball_speed_x = -ball_speed_x
                offset = (ball.centery - left_paddle.centery) / (PADDLE_HEIGHT / 2)
                ball_speed_y = BALL_SPEED_Y * offset
    if ball_speed_x > 0 and ball.colliderect(right_paddle):
        ball.right = right_paddle.left
        ball_speed_x = -ball_speed_x
        offset = (ball.centery - right_paddle.centery) / (PADDLE_HEIGHT / 2)
        ball_speed_y = BALL_SPEED_Y * offset  # 球右拍碰撞
    if ball.right < 0:
        right_score += 1
        reset_ball()
    if ball.left > WIDTH:
        left_score += 1
        reset_ball()
    screen.fill(BLACK)  # 绘制
    pygame.draw.rect(screen, WHITE, left_paddle)
    pygame.draw.rect(screen, WHITE, right_paddle)
    pygame.draw.ellipse(screen, RED, ball)
    pygame.draw.aaline(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT))  # 中线
    left_text = font.render(str(left_score), True, BLUE)
    right_text = font.render(str(right_score), True, BLUE)
    screen.blit(left_text, (WIDTH//4 - left_text.get_width()//2, 20))
    screen.blit(right_text, (3*WIDTH//4 - right_text.get_width()//2, 20))
    pygame.display.flip()
    clock.tick(FPS)


pygame.quit()
sys.exit()
