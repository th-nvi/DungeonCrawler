import pygame
from game_map import walls
from enemy import Enemy
from player import Player

pygame.init()

# ================= WINDOW =================
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dungeon Crawler")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 36)

# ================= PLAYER =================
player = Player(100, 100)

# ================= ENEMIES =================
enemies = [
    Enemy(300, 300),
    Enemy(500, 200),
    Enemy(600, 400)
]

# ================= COINS =================
coins = [
    pygame.Rect(200, 200, 20, 20),
    pygame.Rect(500, 300, 20, 20)
]

score = 0

running = True

# ================= MAIN LOOP =================
while running:

    clock.tick(60)

    # ================= EVENTS =================
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # ================= INPUT =================
    keys = pygame.key.get_pressed()

    # ================= PLAYER MOVEMENT =================
    player.move(keys, walls)

    # ================= ENEMY MOVEMENT =================
    for enemy in enemies:
        enemy.move(walls)

    # ================= ATTACK =================
    attack_rect = None

    if keys[pygame.K_SPACE]:

        attack_rect = pygame.Rect(
            player.rect.x - 10,
            player.rect.y - 10,
            60,
            60
        )

        for enemy in enemies[:]:

            if attack_rect.colliderect(enemy.rect):

                enemy.health -= 10

                if enemy.health <= 0:
                    enemies.remove(enemy)

    # ================= COINS =================
    for coin in coins[:]:

        if player.rect.colliderect(coin):

            coins.remove(coin)

            score += 1

    # ================= DAMAGE =================
    for enemy in enemies:

        if player.rect.colliderect(enemy.rect):

            player.health -= 1

    # ================= DRAW =================
    screen.fill((30, 30, 30))

    # ================= WALLS =================
    for wall in walls:

        pygame.draw.rect(
            screen,
            (100, 100, 100),
            wall
        )

    # ================= PLAYER =================
    player.draw(screen)

    # ================= ENEMIES =================
    for enemy in enemies:
        enemy.draw(screen)

    # ================= ATTACK VISUAL =================
    if attack_rect:

        pygame.draw.rect(
            screen,
            (255, 255, 0),
            attack_rect,
            2
        )

    # ================= COINS =================
    for coin in coins:

        pygame.draw.rect(
            screen,
            (255, 215, 0),
            coin
        )

    # ================= UI =================
    health_text = font.render(
        f"Health: {player.health}",
        True,
        (255, 255, 255)
    )

    score_text = font.render(
        f"Score: {score}",
        True,
        (255, 255, 255)
    )

    screen.blit(health_text, (10, 10))
    screen.blit(score_text, (10, 50))

    # ================= VICTORY =================
    if len(enemies) == 0:

        victory_text = font.render(
            "YOU WIN!",
            True,
            (0, 255, 0)
        )

        screen.blit(victory_text, (300, 250))

        pygame.display.flip()

        pygame.time.delay(3000)

        running = False

    # ================= GAME OVER =================
    elif player.health <= 0:

        game_over = font.render(
            "GAME OVER",
            True,
            (255, 0, 0)
        )

        screen.blit(game_over, (300, 250))

        pygame.display.flip()

        pygame.time.delay(3000)

        running = False

    # ================= UPDATE SCREEN =================
    pygame.display.flip()

pygame.quit()
