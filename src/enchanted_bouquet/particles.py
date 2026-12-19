"""Lightweight particle systems used for petals, pollen and drifting dust."""
import math
import random
import pygame

class Sparkle:
    def __init__(self, width, height, rng):
        self.width, self.height = width, height
        self.reset(rng, initial=True)

    def reset(self, rng, initial=False):
        self.x = rng.uniform(0, self.width)
        self.y = rng.uniform(0, self.height) if initial else self.height + rng.uniform(0, 30)
        self.speed = rng.uniform(8, 34)
        self.phase = rng.uniform(0, math.tau)
        self.size = rng.choice([1, 1, 2, 2, 3])
        self.gold = rng.random() < 0.62

    def update(self, dt, t, rng):
        self.y -= self.speed * dt
        self.x += math.sin(t * 0.7 + self.phase) * 7 * dt
        if self.y < -8:
            self.reset(rng)

    def draw(self, surface, t):
        pulse = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 2.8 + self.phase))
        alpha = int(220 * pulse)
        color = (255, 204, 137) if self.gold else (184, 164, 255)
        pygame.draw.circle(surface, (*color, alpha), (int(self.x), int(self.y)), self.size)
        if self.size >= 2 and pulse > 0.82:
            x, y = int(self.x), int(self.y)
            pygame.draw.line(surface, (*color, alpha), (x-4, y), (x+4, y), 1)
            pygame.draw.line(surface, (*color, alpha), (x, y-4), (x, y+4), 1)

class PetalMote:
    def __init__(self, x, y, color, rng):
        self.x, self.y = x, y
        self.vx = rng.uniform(-20, 20)
        self.vy = rng.uniform(-35, -8)
        self.phase = rng.uniform(0, math.tau)
        self.color = color
        self.life = rng.uniform(1.0, 2.5)
        self.age = 0.0

    def update(self, dt):
        self.age += dt
        self.x += (self.vx + math.sin(self.age * 2 + self.phase) * 10) * dt
        self.y += self.vy * dt
        return self.age < self.life

    def draw(self, surface):
        fade = max(0, 1 - self.age / self.life)
        alpha = int(190 * fade)
        pygame.draw.circle(surface, (*self.color, alpha), (int(self.x), int(self.y)), 2)
