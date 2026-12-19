"""Run the live bouquet animation or export it as a GIF."""
import argparse
import os
import pygame
from PIL import Image
from .config import Settings
from .scene import Scene

def parse_args():
    p = argparse.ArgumentParser(description="Render a cinematic enchanted flower bouquet.")
    p.add_argument("--width", type=int, default=960)
    p.add_argument("--height", type=int, default=720)
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--seed", type=int, default=12)
    p.add_argument("--export-gif", metavar="PATH", help="Export a looping GIF instead of opening the live window.")
    p.add_argument("--duration", type=float, default=6.0, help="GIF duration in seconds (default: 6).")
    p.add_argument("--gif-fps", type=int, default=15, help="GIF frame rate (default: 15).")
    return p.parse_args()

def export_gif(scene, path, duration, fps):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    frames = []
    total = max(2, int(duration * fps))
    dt = 1.0 / fps
    for frame in range(total):
        t = frame * dt
        scene.update(dt, t)
        surface = scene.render(t)
        # Pillow expects RGB/RGBA; pygame's buffer is width-major.
        raw = pygame.image.tostring(surface, "RGB")
        frames.append(Image.frombytes("RGB", surface.get_size(), raw))
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=int(1000/fps), loop=0, optimize=True)
    print(f"GIF saved: {os.path.abspath(path)} ({total} frames)")

def run_live(scene, settings):
    screen = pygame.display.set_mode((settings.width, settings.height))
    pygame.display.set_caption("Enchanted Bouquet — Generative Art")
    clock = pygame.time.Clock()
    running, t = True, 0.0
    while running:
        dt = min(clock.tick(settings.fps) / 1000.0, 0.05)
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False
        t += dt
        scene.update(dt, t)
        frame = scene.render(t)
        screen.blit(frame, (0,0))
        pygame.display.flip()
    pygame.quit()

def main():
    args = parse_args()
    settings = Settings(width=args.width, height=args.height, fps=args.fps, seed=args.seed)
    pygame.init()
    scene = Scene(settings)
    if args.export_gif:
        export_gif(scene, args.export_gif, args.duration, args.gif_fps)
        pygame.quit()
    else:
        run_live(scene, settings)

if __name__ == "__main__":
    main()
