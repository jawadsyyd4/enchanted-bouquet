"""Background gradients, glow compositing and subtle vignette."""
import math
import numpy as np
import pygame

def make_background(width, height, base=(7, 5, 20)):
    # NumPy builds the vertical RGB gradient in one vectorized operation.
    vertical = np.linspace(0.0, 1.0, height, dtype=np.float32)
    pixels = np.empty((width, height, 3), dtype=np.uint8)
    for channel, extra in enumerate((9, 4, 22)):
        pixels[:, :, channel] = (base[channel] + vertical[None, :] * extra).astype(np.uint8)
    bg = pygame.surfarray.make_surface(pixels)
    # A soft purple halo behind the bouquet.
    halo = pygame.Surface((width, height), pygame.SRCALPHA)
    pygame.draw.circle(halo, (94, 40, 145, 28), (width//2, int(height*.48)), int(min(width,height)*.38))
    return bg, halo

def add_glow(canvas, glow):
    # Downsample/upsample creates a cheap soft bloom without external graphics libraries.
    small = pygame.transform.smoothscale(glow, (max(1, glow.get_width()//5), max(1, glow.get_height()//5)))
    bloom = pygame.transform.smoothscale(small, glow.get_size())
    canvas.blit(bloom, (0,0), special_flags=pygame.BLEND_RGBA_ADD)
    canvas.blit(glow, (0,0), special_flags=pygame.BLEND_RGBA_ADD)

def draw_vignette(surface):
    w, h = surface.get_size()
    overlay = pygame.Surface((w,h), pygame.SRCALPHA)
    # A restrained edge darkening gives the scene a cinematic frame.
    for i in range(5):
        inset = i * 13
        alpha = 10 + i * 5
        pygame.draw.rect(overlay, (0,0,8,alpha), (inset,inset,w-2*inset,h-2*inset), width=18)
    surface.blit(overlay, (0,0))
