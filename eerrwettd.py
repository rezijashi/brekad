import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Breakout")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
B_BLUE = (0, 0, 150)
B_RED = (100, 0, 0)
RED = (255, 0, 0)
ORANGE = (255, 165, 0)
GREEN = (0, 255, 0)

clock = pygame.time.Clock()
FPS = 60

lives = 3
level = 2
paddle = pygame.Rect(WIDTH // 2 - 50, HEIGHT - 40, 100, 15)

balls = []


def spawn_ball(x, y, sx, sy):
    balls.append({'rect': pygame.Rect(x, y, 20, 20), 'sx': sx, 'sy': sy})


spawn_ball(WIDTH // 2, HEIGHT // 2, 4, -4)

bricks = []


def create_bricks(lvl):
    bricks.clear()
    cols = 8
    if lvl == 1:
        rows = 4
        for r in range(rows):
            for c in range(cols):
                rect = pygame.Rect(c * (WIDTH // cols) + 2, (r + 1) * 35, (WIDTH // cols) - 4, 30)
                bricks.append([rect, 4 - r])
    else:
        rows = 4
        for r in range(rows):
            for c in range(cols):
                rect = pygame.Rect(c * (WIDTH // cols) + 2, (r + 1) * 35, (WIDTH // cols) - 4, 30)
                bricks.append([rect, 5 - r])


create_bricks(level)


def count_unique_hp(brick_list):
    return len(set(b[1] for b in brick_list))


initial_hp_count = count_unique_hp(bricks)
cloned_this_level = False

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left > 0: paddle.x -= 7
    if keys[pygame.K_RIGHT] and paddle.right < WIDTH: paddle.x += 7

    for b_obj in balls[:]:
        ball = b_obj['rect']
        ball.x += b_obj['sx']
        ball.y += b_obj['sy']

        if ball.left <= 0 or ball.right >= WIDTH: b_obj['sx'] *= -1
        if ball.top <= 0: b_obj['sy'] *= -1

        if ball.colliderect(paddle):
            b_obj['sy'] *= -1
            ball.bottom = paddle.top

        for br in bricks[:]:
            if ball.colliderect(br[0]):
                b_obj['sy'] *= -1
                br[1] -= 1
                if br[1] <= 0:
                    bricks.remove(br)

                    current_hp_count = count_unique_hp(bricks)

                    if initial_hp_count > current_hp_count > 0:
                        initial_hp_count = current_hp_count
                        for bo in balls:
                            bo['sx'] *= 1.1
                            bo['sy'] *= 1.1

                    if level == 2 and not cloned_this_level:
                        if len(bricks) <= 16:
                            spawn_ball(WIDTH // 2, HEIGHT // 2, -4, -4)
                            lives += 1
                            cloned_this_level = True
                break

        if ball.bottom >= HEIGHT:
            if b_obj in balls:
                balls.remove(b_obj)

    if not balls:
        lives -= 1
        if lives > 0:
            spawn_ball(WIDTH // 2, HEIGHT // 2, 4, -4)
        else:
            running = False

    if not bricks:
        if level == 1:
            level = 2
            create_bricks(level)
            initial_hp_count = count_unique_hp(bricks)
            cloned_this_level = False
            balls.clear()
            spawn_ball(WIDTH // 2, HEIGHT // 2, 4, -4)
        else:
            running = False

    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, paddle)
    for b_obj in balls:
        pygame.draw.circle(screen, WHITE, b_obj['rect'].center, 10)

    for br in bricks:
        rect, hp = br[0], br[1]
        if hp == 5:
            color = B_BLUE
        elif hp == 4:
            color = B_RED
        elif hp == 3:
            color = RED
        elif hp == 2:
            color = ORANGE
        else:
            color = GREEN
        pygame.draw.rect(screen, color, rect)

    for i in range(lives):
        pygame.draw.circle(screen, WHITE, (30 + (i * 20), 20), 5)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()