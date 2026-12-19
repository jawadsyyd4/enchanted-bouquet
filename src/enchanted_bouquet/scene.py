"""Scene orchestration shared by live playback and GIF export."""
import math
import random
import pygame
from .config import Settings, PALETTE
from .particles import Sparkle
from .flowers import Bouquet
from .butterflies import Butterfly
from .effects import make_background, add_glow, draw_vignette

class Scene:
    def __init__(self, settings=None):
        self.settings = settings or Settings()
        self.rng = random.Random(self.settings.seed)
        w, h = self.settings.width, self.settings.height
        self.background, self.halo = make_background(w, h, self.settings.background)
        self.bouquet = Bouquet(w, h)
        self.sparkles = [Sparkle(w, h, self.rng) for _ in range(150)]
        self.butterflies = [
            Butterfly(w*.25, h*.40, 95, .4, (255, 178, 218)),
            Butterfly(w*.76, h*.34, 105, 2.5, (185, 164, 255)),
            Butterfly(w*.67, h*.62, 75, 4.0, (255, 207, 145)),
        ]

    def render(self, t, target=None):
        w, h = self.settings.width, self.settings.height
        canvas = target or pygame.Surface((w,h))
        canvas.blit(self.background, (0,0))
        canvas.blit(self.halo, (0,0))
        glow = pygame.Surface((w,h), pygame.SRCALPHA)
        self.bouquet.draw(glow, t)
        for sparkle in self.sparkles:
            sparkle.draw(glow, t)
        for butterfly in self.butterflies:
            butterfly.draw(glow, t)
        add_glow(canvas, glow)
        # A few crisp highlights remain above the bloom.
        for sparkle in self.sparkles:
            if math.sin(t*2.8 + sparkle.phase) > .82:
                pygame.draw.circle(canvas, (255, 228, 183), (int(sparkle.x), int(sparkle.y)), 1)
        draw_vignette(canvas)
        return canvas

    def update(self, dt, t):
        for sparkle in self.sparkles:
            sparkle.update(dt, t, self.rng)
