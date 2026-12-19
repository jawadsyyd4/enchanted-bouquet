"""A few softly glowing butterflies following looping flight paths."""
import math
import pygame

class Butterfly:
    def __init__(self, anchor_x, anchor_y, radius, phase, color):
        self.ax, self.ay, self.radius = anchor_x, anchor_y, radius
        self.phase, self.color = phase, color

    def draw(self, surface, t):
        a = t * 0.62 + self.phase
        x = self.ax + math.cos(a) * self.radius
        y = self.ay + math.sin(a * 1.35) * self.radius * 0.55
        flap = 0.35 + abs(math.sin(t * 8 + self.phase)) * 0.65
        spread = 8 + 10 * flap
        c = self.color
        # Wing pairs and body.
        pygame.draw.ellipse(surface, (*c, 170), (int(x-spread), int(y-9), int(spread), 15))
        pygame.draw.ellipse(surface, (*c, 145), (int(x), int(y-9), int(spread), 15))
        pygame.draw.ellipse(surface, (255, 232, 204, 220), (int(x-1), int(y-5), 3, 12))
        pygame.draw.circle(surface, (255, 220, 170, 180), (int(x), int(y)), 2)
