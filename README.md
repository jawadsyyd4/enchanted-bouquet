# ✨ Enchanted Bouquet

A cinematic generative-art scene made with **Python, NumPy-ready workflows, and Pygame**: luminous layered flowers, drifting golden dust, looping butterflies, and a soft bloom effect. Run it as a live desktop animation or export a looping GIF for your README, portfolio, or social posts.

> Built with free, open-source Python libraries. No API keys, paid services, or external assets required.

## Preview

The scene is generated entirely in code. Run it locally to see the live animation.

## Browser demo (GitHub Pages)

This repository also includes a standalone browser version. It uses HTML, CSS, and Canvas JavaScript, so visitors can experience the animated bouquet without installing Python.

### Preview locally

Open `index.html` in a modern browser, or use VS Code Live Server.

### Publish the website with GitHub Pages

1. Push the repository to GitHub.
2. Open the repository's **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**.
4. Select the `main` branch and `/ (root)` folder, then save.
5. Wait for GitHub Pages to publish. Your site will be available at `https://YOUR_USERNAME.github.io/enchanted-bouquet/`.

The Python desktop animation remains available separately through `python run.py`.

## Features

- Procedurally drawn bouquet with seven layered flowers and gently pulsing petals.
- Three butterflies following smooth looping flight paths.
- 150 floating sparkles with twinkle and drift.
- Soft bloom, atmospheric gradient, and subtle vignette.
- Deterministic composition with a configurable random seed.
- Live Pygame window and looping GIF export.

## Requirements

- Python 3.10+
- Pygame
- Pillow
- NumPy is included in the environment requirements for future particle-system extensions; the current renderer uses Pygame's drawing primitives.

## Quick start

```bash
git clone https://github.com/YOUR_USERNAME/enchanted-bouquet.git
cd enchanted-bouquet

python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Run the live animation

```bash
python run.py
```

If you prefer running the module from the package directory, install it in editable mode after adding your own packaging metadata, or use:

```bash
python run.py
```

### Export a looping GIF

```bash
python run.py --export-gif exports/enchanted-bouquet.gif
```

Customize the output:

```bash
python run.py \
  --export-gif exports/bouquet.gif \
  --duration 8 \
  --gif-fps 15 \
  --width 960 \
  --height 720 \
  --seed 42
```

On Windows PowerShell, use `$env:PYTHONPATH="src"` before the command.

## Controls

- Close the window or press **Esc** to exit the live animation.
- GIF export runs from the command line and saves a seamless looping animation.

## Project structure

```text
enchanted-bouquet/
├── index.html                 # GitHub Pages website entry point
├── assets/
│   ├── css/
│   │   └── style.css          # Responsive visual design
│   └── js/
│       └── animation.js       # Browser-based Canvas animation
├── src/
│   └── enchanted_bouquet/     # Python generative-art implementation
│       ├── __init__.py
│       ├── config.py
│       ├── particles.py
│       ├── flowers.py
│       ├── butterflies.py
│       ├── effects.py
│       ├── scene.py
│       └── main.py
├── run.py                     # Python launcher
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

