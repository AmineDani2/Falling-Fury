import pygame
import random

pygame.init()

WIDTH, HEIGHT = 500, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Drop Zone")

clock = pygame.time.Clock()

background = pygame.image.load("map.jpg")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

player_img = pygame.image.load("player.png").convert_alpha()
apple_img = pygame.image.load("apple.png").convert_alpha()
rock_img = pygame.image.load("rock.png").convert_alpha()

player_img = pygame.transform.scale(player_img, (80, 80))
apple_img = pygame.transform.scale(apple_img, (45, 45))
rock_img = pygame.transform.scale(rock_img, (50, 50))

player = player_img.get_rect(center=(WIDTH // 2, HEIGHT - 60))

font = pygame.font.SysFont(None, 34)
big_font = pygame.font.SysFont(None, 60)

score = 0
best_score = 0
speed = 5

apples = []
rocks = []

def make_apple():
    return apple_img.get_rect(
        midtop=(random.randint(25, WIDTH - 25), random.randint(-300, -40))
    )

def make_rock():
    return rock_img.get_rect(
        midtop=(random.randint(25, WIDTH - 25), random.randint(-500, -80))
    )

def reset_objects():
    global apples, rocks
    amount = 1 + score // 10
    apples = [make_apple() for _ in range(amount)]
    rocks = [make_rock() for _ in range(amount)]

def reset_game():
    global score, speed
    score = 0
    speed = 5
    player.center = (WIDTH // 2, HEIGHT - 60)
    reset_objects()

def show_game_over(final_score):
    screen.blit(background, (0, 0))

    game_over_text = big_font.render("Game Over", True, (255, 255, 255))
    score_text = font.render(f"Final Score: {final_score}", True, (255, 255, 255))
    best_text = font.render(f"Best Score: {best_score}", True, (255, 255, 255))
    restart_text = font.render("Restarting...", True, (255, 255, 255))

    screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, 200))
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 270))
    screen.blit(best_text, (WIDTH // 2 - best_text.get_width() // 2, 310))
    screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, 350))

    pygame.display.update()
    pygame.time.delay(2000)

reset_objects()

running = True
while running:
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= 6

    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += 6

    amount_needed = 1 + score // 10

    while len(apples) < amount_needed:
        apples.append(make_apple())

    while len(rocks) < amount_needed:
        rocks.append(make_rock())

    # APPLES
    for apple in apples:
        apple.y += speed

        if apple.colliderect(player):
            score += 1

            if score > best_score:
                best_score = score

            speed = 5 + score // 10

            apple.x = random.randint(25, WIDTH - 25)
            apple.y = random.randint(-300, -40)

        if apple.y > HEIGHT:
            apple.x = random.randint(25, WIDTH - 25)
            apple.y = random.randint(-300, -40)

    # ROCKS
    for rock in rocks:
        rock.y += speed + 1

        if rock.colliderect(player):
            final_score = score

            if final_score > best_score:
                best_score = final_score

            show_game_over(final_score)
            reset_game()

        if rock.y > HEIGHT:
            rock.x = random.randint(25, WIDTH - 25)
            rock.y = random.randint(-500, -80)

    screen.blit(player_img, player)

    for apple in apples:
        screen.blit(apple_img, apple)

    for rock in rocks:
        screen.blit(rock_img, rock)

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    best_text = font.render(f"Best: {best_score}", True, (255, 255, 255))

    screen.blit(score_text, (10, 10))
    screen.blit(best_text, (10, 45))

    pygame.display.update()
    clock.tick(60)

pygame.quit()