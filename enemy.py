import pygame
import random

class Enemy:

    def __init__(self, x, y):

        self.rect = pygame.Rect(x, y, 40, 40)

        self.speed = 2

        self.health = 30

        self.direction = random.choice(
            ["left", "right"]
        )

    def move(self, walls):

        old_x = self.rect.x

        if self.direction == "left":
            self.rect.x -= self.speed

        else:
            self.rect.x += self.speed

        # ================= WALL COLLISION =================
        for wall in walls:

            if self.rect.colliderect(wall):

                self.rect.x = old_x

                self.direction = random.choice(
                    ["left", "right"]
                )

        # ================= RANDOM MOVEMENT =================
        if random.randint(1, 100) == 1:

            self.direction = random.choice(
                ["left", "right"]
            )

        # ================= SCREEN LIMITS =================
        if self.rect.left < 0:
            self.rect.left = 0

        if self.rect.right > 800:
            self.rect.right = 800

    def draw(self, screen):

        pygame.draw.rect(
            screen,
            (255, 0, 0),
            self.rect
        )