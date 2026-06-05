import pygame

class Player:

    def __init__(self, x, y):

        self.rect = pygame.Rect(x, y, 40, 40)

        self.speed = 5

        self.health = 100

    def move(self, keys, walls):

        old_x = self.rect.x
        old_y = self.rect.y

        dx = 0
        dy = 0

        if keys[pygame.K_LEFT]:
            dx -= self.speed

        if keys[pygame.K_RIGHT]:
            dx += self.speed

        if keys[pygame.K_UP]:
            dy -= self.speed

        if keys[pygame.K_DOWN]:
            dy += self.speed

        self.rect.x += dx
        self.rect.y += dy

        # ================= WALL COLLISION =================
        for wall in walls:

            if self.rect.colliderect(wall):

                self.rect.x = old_x
                self.rect.y = old_y

        # ================= SCREEN BOUNDARIES =================
        if self.rect.left < 0:
            self.rect.left = 0

        if self.rect.right > 800:
            self.rect.right = 800

        if self.rect.top < 0:
            self.rect.top = 0

        if self.rect.bottom > 600:
            self.rect.bottom = 600

    def draw(self, screen):

        pygame.draw.rect(
            screen,
            (0, 255, 0),
            self.rect
        )