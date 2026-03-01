from PIL import Image

# === 1. Personnage vu de dessus (16x16) ===
T = None  # Transparent
K = (30, 30, 30)       # Noir (contour)
S = (255, 210, 160)    # Peau
H = (100, 60, 30)      # Cheveux
G = (50, 140, 70)      # Tunique verte
D = (35, 100, 50)      # Tunique sombre
B = (80, 60, 40)       # Bottes/ceinture
W = (200, 200, 210)    # Épée/métal
Y = (240, 200, 50)     # Boucle dorée

char_data = [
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

SCALE = 4
img_char = Image.new("RGBA", (16 * SCALE, 16 * SCALE), (0, 0, 0, 0))
for y, row in enumerate(char_data):
    for x, color in enumerate(row):
        if color is not None:
            rgba = color + (255,)
            for dy in range(SCALE):
                for dx in range(SCALE):
                    img_char.putpixel((x * SCALE + dx, y * SCALE + dy), rgba)

img_char.save("/Users/loicdescotte/dev/ai/character.png")
print("character.png créé (64x64)")

# === 2. Bloc de mur en briques (16x16) ===
R1 = (180, 70, 50)     # Brique rouge
R2 = (160, 55, 40)     # Brique rouge foncé
R3 = (200, 85, 60)     # Brique rouge clair
M  = (120, 110, 90)    # Mortier/joint

brick_data = [
    [M, M, M, M, M, M, M, M, M, M, M, M, M, M, M, M],
    [R1,R1,R1,R2,R1,R1,R1,M, R3,R1,R2,R1,R1,R1,R3,R1],
    [R1,R2,R1,R1,R1,R3,R1,M, R1,R1,R1,R2,R1,R1,R1,R1],
    [R1,R1,R3,R1,R1,R1,R2,M, R1,R2,R1,R1,R3,R1,R1,R2],
    [M, M, M, M, M, M, M, M, M, M, M, M, M, M, M, M],
    [R1,R1,M, R1,R2,R1,R1,R3,R1,R1,R1,M, R1,R1,R2,R1],
    [R3,R1,M, R1,R1,R3,R1,R1,R2,R1,R1,M, R1,R3,R1,R1],
    [R1,R2,M, R2,R1,R1,R2,R1,R1,R3,R1,M, R2,R1,R1,R3],
    [M, M, M, M, M, M, M, M, M, M, M, M, M, M, M, M],
    [R1,R1,R1,R2,R1,R1,R1,M, R1,R1,R3,R1,R1,R2,R1,R1],
    [R2,R1,R3,R1,R1,R1,R1,M, R1,R1,R1,R1,R3,R1,R1,R2],
    [R1,R1,R1,R1,R2,R3,R1,M, R2,R1,R1,R2,R1,R1,R1,R1],
    [M, M, M, M, M, M, M, M, M, M, M, M, M, M, M, M],
    [R3,R1,M, R1,R1,R2,R1,R1,R1,R3,R1,M, R1,R1,R1,R2],
    [R1,R1,M, R2,R1,R1,R3,R1,R1,R1,R2,M, R3,R1,R2,R1],
    [R1,R2,M, R1,R3,R1,R1,R2,R1,R1,R1,M, R1,R1,R1,R3],
]

img_brick = Image.new("RGBA", (16 * SCALE, 16 * SCALE), (0, 0, 0, 0))
for y, row in enumerate(brick_data):
    for x, color in enumerate(row):
        rgba = color + (255,)
        for dy in range(SCALE):
            for dx in range(SCALE):
                img_brick.putpixel((x * SCALE + dx, y * SCALE + dy), rgba)

img_brick.save("/Users/loicdescotte/dev/ai/brick_wall.png")
print("brick_wall.png créé (64x64)")
