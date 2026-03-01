from PIL import Image

SCALE = 4
T = None                # Transparent
K = (30, 30, 30)        # Noir (contour)
S = (255, 210, 160)     # Peau
H = (100, 60, 30)       # Cheveux
G = (50, 140, 70)       # Tunique verte
D = (35, 100, 50)       # Tunique sombre
B = (80, 60, 40)        # Bottes
Y = (240, 200, 50)      # Boucle dorée

def make_image(data, filename):
    w = len(data[0])
    h = len(data)
    img = Image.new("RGBA", (w * SCALE, h * SCALE), (0, 0, 0, 0))
    for y, row in enumerate(data):
        for x, color in enumerate(row):
            if color is not None:
                rgba = color + (255,)
                for dy in range(SCALE):
                    for dx in range(SCALE):
                        img.putpixel((x * SCALE + dx, y * SCALE + dy), rgba)
    img.save(filename)
    return img

# =============================================
# DIRECTION: BAS (face) - 3 frames
# =============================================
down_idle = [
    [T, T, T, T, T, K, K, K, K, K, K, T, T, T, T, T],
    [T, T, T, T, K, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, K, S, S, K, S, S, S, S, K, S, S, K, T, T],
    [T, T, K, S, S, K, S, S, S, S, K, S, S, K, T, T],
    [T, T, T, K, S, S, S, K, K, S, S, S, K, T, T, T],
    [T, T, T, T, K, S, S, S, S, S, S, K, T, T, T, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, K, G, G, G, G, Y, B, Y, G, G, G, G, G, K, T],
    [T, K, G, D, G, G, G, G, G, G, G, G, D, G, K, T],
    [T, K, S, D, G, G, G, G, G, G, G, G, D, S, K, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, T, T, K, B, B, G, G, G, G, B, B, K, T, T, T],
    [T, T, T, K, B, B, K, T, T, K, B, B, K, T, T, T],
    [T, T, T, T, K, K, T, T, T, T, K, K, T, T, T, T],
]

down_walk1 = [
    [T, T, T, T, T, K, K, K, K, K, K, T, T, T, T, T],
    [T, T, T, T, K, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, K, S, S, K, S, S, S, S, K, S, S, K, T, T],
    [T, T, K, S, S, K, S, S, S, S, K, S, S, K, T, T],
    [T, T, T, K, S, S, S, K, K, S, S, S, K, T, T, T],
    [T, T, T, T, K, S, S, S, S, S, S, K, T, T, T, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, K, G, G, G, G, Y, B, Y, G, G, G, G, G, K, T],
    [T, K, G, D, G, G, G, G, G, G, G, G, D, G, K, T],
    [T, K, S, D, G, G, G, G, G, G, G, G, D, S, K, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, T, K, B, B, K, G, G, G, G, K, B, B, K, T, T],
    [T, T, K, B, B, K, T, T, T, T, T, K, K, T, T, T],
    [T, T, T, K, K, T, T, T, T, T, T, T, T, T, T, T],
]

down_walk2 = [
    [T, T, T, T, T, K, K, K, K, K, K, T, T, T, T, T],
    [T, T, T, T, K, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, K, S, S, K, S, S, S, S, K, S, S, K, T, T],
    [T, T, K, S, S, K, S, S, S, S, K, S, S, K, T, T],
    [T, T, T, K, S, S, S, K, K, S, S, S, K, T, T, T],
    [T, T, T, T, K, S, S, S, S, S, S, K, T, T, T, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, K, G, G, G, G, Y, B, Y, G, G, G, G, G, K, T],
    [T, K, G, D, G, G, G, G, G, G, G, G, D, G, K, T],
    [T, K, S, D, G, G, G, G, G, G, G, G, D, S, K, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, T, K, B, B, K, G, G, G, G, K, B, B, K, T, T],
    [T, T, T, K, K, T, T, T, T, T, K, B, B, K, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, K, K, T, T, T],
]

# =============================================
# DIRECTION: HAUT (dos) - 3 frames
# =============================================
up_idle = [
    [T, T, T, T, T, K, K, K, K, K, K, T, T, T, T, T],
    [T, T, T, T, K, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, K, H, H, H, H, H, H, H, H, H, H, K, T, T],
    [T, T, K, S, H, H, H, H, H, H, H, H, S, K, T, T],
    [T, T, T, K, S, S, H, H, H, H, S, S, K, T, T, T],
    [T, T, T, T, K, K, K, K, K, K, K, K, T, T, T, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, K, G, G, G, G, G, G, G, G, G, G, G, G, K, T],
    [T, K, G, D, G, G, G, G, G, G, G, G, D, G, K, T],
    [T, K, S, D, G, G, G, G, G, G, G, G, D, S, K, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, T, T, K, B, B, G, G, G, G, B, B, K, T, T, T],
    [T, T, T, K, B, B, K, T, T, K, B, B, K, T, T, T],
    [T, T, T, T, K, K, T, T, T, T, K, K, T, T, T, T],
]

up_walk1 = [
    [T, T, T, T, T, K, K, K, K, K, K, T, T, T, T, T],
    [T, T, T, T, K, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, K, H, H, H, H, H, H, H, H, H, H, K, T, T],
    [T, T, K, S, H, H, H, H, H, H, H, H, S, K, T, T],
    [T, T, T, K, S, S, H, H, H, H, S, S, K, T, T, T],
    [T, T, T, T, K, K, K, K, K, K, K, K, T, T, T, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, K, G, G, G, G, G, G, G, G, G, G, G, G, K, T],
    [T, K, G, D, G, G, G, G, G, G, G, G, D, G, K, T],
    [T, K, S, D, G, G, G, G, G, G, G, G, D, S, K, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, T, K, B, B, K, G, G, G, G, K, B, B, K, T, T],
    [T, T, K, B, B, K, T, T, T, T, T, K, K, T, T, T],
    [T, T, T, K, K, T, T, T, T, T, T, T, T, T, T, T],
]

up_walk2 = [
    [T, T, T, T, T, K, K, K, K, K, K, T, T, T, T, T],
    [T, T, T, T, K, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, H, K, T, T, T],
    [T, T, K, H, H, H, H, H, H, H, H, H, H, K, T, T],
    [T, T, K, S, H, H, H, H, H, H, H, H, S, K, T, T],
    [T, T, T, K, S, S, H, H, H, H, S, S, K, T, T, T],
    [T, T, T, T, K, K, K, K, K, K, K, K, T, T, T, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, K, G, G, G, G, G, G, G, G, G, G, G, G, K, T],
    [T, K, G, D, G, G, G, G, G, G, G, G, D, G, K, T],
    [T, K, S, D, G, G, G, G, G, G, G, G, D, S, K, T],
    [T, T, K, K, G, G, G, G, G, G, G, G, K, K, T, T],
    [T, T, K, B, B, K, G, G, G, G, K, B, B, K, T, T],
    [T, T, T, K, K, T, T, T, T, T, K, B, B, K, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, K, K, T, T, T],
]

# =============================================
# DIRECTION: GAUCHE - 3 frames
# =============================================
left_idle = [
    [T, T, T, T, T, K, K, K, K, K, T, T, T, T, T, T],
    [T, T, T, T, K, H, H, H, H, H, K, T, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, K, H, H, S, S, S, S, K, K, T, T, T, T, T],
    [T, T, K, H, S, S, K, S, S, S, K, T, T, T, T, T],
    [T, T, T, K, S, S, S, S, K, K, T, T, T, T, T, T],
    [T, T, T, T, K, S, S, S, K, T, T, T, T, T, T, T],
    [T, T, T, K, K, G, G, G, G, G, K, T, T, T, T, T],
    [T, T, K, S, G, G, G, Y, B, G, G, K, T, T, T, T],
    [T, T, K, S, D, G, G, G, G, G, G, K, T, T, T, T],
    [T, T, T, K, D, G, G, G, G, G, K, T, T, T, T, T],
    [T, T, T, K, G, G, G, G, G, G, K, T, T, T, T, T],
    [T, T, T, T, K, B, B, G, B, B, K, T, T, T, T, T],
    [T, T, T, T, K, B, B, K, B, B, K, T, T, T, T, T],
    [T, T, T, T, T, K, K, T, T, K, K, T, T, T, T, T],
]

left_walk1 = [
    [T, T, T, T, T, K, K, K, K, K, T, T, T, T, T, T],
    [T, T, T, T, K, H, H, H, H, H, K, T, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, K, H, H, S, S, S, S, K, K, T, T, T, T, T],
    [T, T, K, H, S, S, K, S, S, S, K, T, T, T, T, T],
    [T, T, T, K, S, S, S, S, K, K, T, T, T, T, T, T],
    [T, T, T, T, K, S, S, S, K, T, T, T, T, T, T, T],
    [T, T, T, K, K, G, G, G, G, G, K, T, T, T, T, T],
    [T, T, K, S, G, G, G, Y, B, G, G, K, T, T, T, T],
    [T, T, K, S, D, G, G, G, G, G, G, K, T, T, T, T],
    [T, T, T, K, D, G, G, G, G, G, K, T, T, T, T, T],
    [T, T, T, K, G, G, G, G, G, G, K, T, T, T, T, T],
    [T, T, T, K, B, B, K, G, K, B, B, K, T, T, T, T],
    [T, T, K, B, B, K, T, T, T, T, K, K, T, T, T, T],
    [T, T, T, K, K, T, T, T, T, T, T, T, T, T, T, T],
]

left_walk2 = [
    [T, T, T, T, T, K, K, K, K, K, T, T, T, T, T, T],
    [T, T, T, T, K, H, H, H, H, H, K, T, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, T, K, H, H, H, H, H, H, H, K, T, T, T, T],
    [T, T, K, H, H, S, S, S, S, K, K, T, T, T, T, T],
    [T, T, K, H, S, S, K, S, S, S, K, T, T, T, T, T],
    [T, T, T, K, S, S, S, S, K, K, T, T, T, T, T, T],
    [T, T, T, T, K, S, S, S, K, T, T, T, T, T, T, T],
    [T, T, T, K, K, G, G, G, G, G, K, T, T, T, T, T],
    [T, T, K, S, G, G, G, Y, B, G, G, K, T, T, T, T],
    [T, T, K, S, D, G, G, G, G, G, G, K, T, T, T, T],
    [T, T, T, K, D, G, G, G, G, G, K, T, T, T, T, T],
    [T, T, T, K, G, G, G, G, G, G, K, T, T, T, T, T],
    [T, T, T, K, B, B, K, G, K, B, B, K, T, T, T, T],
    [T, T, T, T, K, K, T, T, K, B, B, K, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, K, K, T, T, T, T, T],
]

# =============================================
# DIRECTION: DROITE - miroir de gauche
# =============================================
def mirror(data):
    return [list(reversed(row)) for row in data]

right_idle = mirror(left_idle)
right_walk1 = mirror(left_walk1)
right_walk2 = mirror(left_walk2)

# =============================================
# Sauvegarder chaque frame individuellement
# =============================================
base = "/Users/loicdescotte/dev/ai/sprites"

import os
os.makedirs(base, exist_ok=True)

frames = {
    "down_idle":  down_idle,
    "down_walk1": down_walk1,
    "down_walk2": down_walk2,
    "up_idle":    up_idle,
    "up_walk1":   up_walk1,
    "up_walk2":   up_walk2,
    "left_idle":  left_idle,
    "left_walk1": left_walk1,
    "left_walk2": left_walk2,
    "right_idle":  right_idle,
    "right_walk1": right_walk1,
    "right_walk2": right_walk2,
}

images = {}
for name, data in frames.items():
    path = f"{base}/{name}.png"
    images[name] = make_image(data, path)
    print(f"  {name}.png")

# =============================================
# Créer une spritesheet complète (4 directions x 3 frames)
# =============================================
TILE = 16 * SCALE  # 64px
sheet = Image.new("RGBA", (3 * TILE, 4 * TILE), (0, 0, 0, 0))

order = [
    ("down_idle",  "down_walk1",  "down_walk2"),
    ("up_idle",    "up_walk1",    "up_walk2"),
    ("left_idle",  "left_walk1",  "left_walk2"),
    ("right_idle", "right_walk1", "right_walk2"),
]

for row, direction in enumerate(order):
    for col, name in enumerate(direction):
        sheet.paste(images[name], (col * TILE, row * TILE))

sheet.save(f"{base}/spritesheet.png")
print(f"\n  spritesheet.png (192x256) créée !")
print("  Layout: colonnes = idle/walk1/walk2, lignes = bas/haut/gauche/droite")
