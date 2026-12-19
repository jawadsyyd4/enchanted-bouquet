"""Shared configuration and palette."""
from dataclasses import dataclass

@dataclass
class Settings:
    width: int = 960
    height: int = 720
    fps: int = 30
    seed: int = 12
    background: tuple = (7, 5, 20)

PALETTE = [
    (255, 105, 177),  # rose
    (204, 120, 255),  # violet
    (255, 174, 210),  # blush
    (128, 170, 255),  # periwinkle
    (255, 195, 115),  # warm gold
]
