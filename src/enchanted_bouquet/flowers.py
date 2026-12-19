"""Procedural flowers built from softly layered petal ellipses."""
import math
import pygame
from .config import PALETTE

class Flower:
    def __init__(self, x, y, scale, color, phase=0.0, petals=10):
        self.x, self.y, self.scale = x, y, scale
        self.color, self.phase, self.petals = color, phase, petals

    def draw(self, surface, t):
        pulse = 1.0 + 0.025 * math.sin(t * 1.8 + self.phase)
        s = self.scale * pulse
        # Petals are layered from the outside inward for a luminous, dimensional look.
        for layer, alpha_scale in ((1.0, 0.20), (0.78, 0.34), (0.54, 0.50)):
            for i in range(self.petals):
                a = math.tau * i / self.petals + self.phase * 0.12 + t * 0.025
                radius = s * 0.39 * layer
                px = self.x + math.cos(a) * radius
                py = self.y + math.sin(a) * radius
                w, h = int(s * 0.34 * layer), int(s * 0.19 * layer)
                petal = pygame.Surface((max(2,w*2), max(2,h*2)), pygame.SRCALPHA)
                c = self.color
                pygame.draw.ellipse(petal, (*c, int(110 * alpha_scale * 4)), (0, 0, max(2,w*2), max(2,h*2)))
                petal = pygame.transform.rotate(petal, -math.degrees(a))
                surface.blit(petal, petal.get_rect(center=(int(px), int(py))))
        # Bright center and tiny pollen lights.
        pygame.draw.circle(surface, (255, 225, 169, 210), (int(self.x), int(self.y)), max(3, int(s*0.105)))
        pygame.draw.circle(surface, (255, 255, 232, 230), (int(self.x-2), int(self.y-2)), max(1, int(s*0.035)))

class Bouquet:
    def __init__(self, width, height):
        cx, cy = width * 0.5, height * 0.52
        self.flowers = [
            Flower(cx-150, cy+28, 145, PALETTE[0], 0.2, 11),
            Flower(cx-72, cy-76, 166, PALETTE[1], 1.2, 12),
            Flower(cx+34, cy-112, 158, PALETTE[2], 2.0, 11),
            Flower(cx+142, cy-26, 148, PALETTE[3], 2.7, 10),
            Flower(cx+40, cy+72, 122, PALETTE[4], 0.8, 10),
            Flower(cx-220, cy-84, 92, PALETTE[3], 1.8, 9),
            Flower(cx+220, cy-118, 98, PALETTE[0], 2.4, 9),
        ]
        self.width, self.height = width, height

    def draw_stems(self, surface, t):
        cx, base = self.width * 0.5, self.height * 0.91
        for i, flower in enumerate(self.flowers):
            start = (int(flower.x), int(flower.y + flower.scale*0.12))
            end = (int(cx + (i-3)*10), int(base))
            pygame.draw.line(surface, (48, 112, 87, 180), start, end, 4)
            # Small leaves along each stem.
            midx, midy = (start[0]+end[0])//2, (start[1]+end[1])//2
            leaf = pygame.Rect(midx-13, midy-5, 27, 11)
            pygame.draw.ellipse(surface, (56, 142, 103, 190), leaf)

    def draw(self, surface, t):
        self.draw_stems(surface, t)
        for flower in self.flowers:
            flower.draw(surface, t)
