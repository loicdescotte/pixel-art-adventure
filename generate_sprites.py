from PIL import Image
import os

SCALE = 4
base = "/Users/loicdescotte/dev/ai/sprites"
os.makedirs(base, exist_ok=True)

T = None
K = (30, 30, 30)

def make_image(data, filename):
    w, h = len(data[0]), len(data)
    img = Image.new("RGBA", (w * SCALE, h * SCALE), (0, 0, 0, 0))
    for y, row in enumerate(data):
        for x, color in enumerate(row):
            if color is not None:
                rgba = color + (255,)
                for dy in range(SCALE):
                    for dx in range(SCALE):
                        img.putpixel((x * SCALE + dx, y * SCALE + dy), rgba)
    img.save(filename)
    print(f"  {os.path.basename(filename)}")
    return img

# === SOL (dalles de pierre) ===
S1 = (160, 155, 140)
S2 = (150, 145, 130)
S3 = (170, 165, 150)
J  = (130, 125, 110)

floor_data = [
    [J, S1,S1,S2,S1,S3,S1,S1,J, S2,S1,S1,S3,S1,S2,S1],
    [S1,S2,S1,S1,S3,S1,S2,S1,S1,S1,S3,S1,S1,S2,S1,S1],
    [S1,S1,S3,S1,S1,S1,S1,S2,S1,S1,S1,S2,S1,S1,S3,S1],
    [S2,S1,S1,S1,S2,S1,S3,S1,S1,S3,S1,S1,S1,S1,S1,S2],
    [S1,S1,S1,S3,S1,S1,S1,S1,S2,S1,S1,S1,S2,S1,S1,S1],
    [S1,S3,S1,S1,S1,S2,S1,S1,S1,S1,S3,S1,S1,S1,S2,S1],
    [S1,S1,S2,S1,S1,S1,S1,S3,S1,S1,S1,S1,S1,S3,S1,S1],
    [J, S1,S1,S1,S3,S1,S2,S1,J, S1,S2,S1,S3,S1,S1,S1],
    [S1,S1,S3,S1,S1,S1,S1,S1,S1,S1,S1,S3,S1,S1,S1,S2],
    [S2,S1,S1,S1,S2,S3,S1,S1,S2,S1,S1,S1,S1,S2,S1,S1],
    [S1,S1,S1,S2,S1,S1,S1,S3,S1,S1,S2,S1,S1,S1,S3,S1],
    [S1,S3,S1,S1,S1,S1,S2,S1,S1,S3,S1,S1,S2,S1,S1,S1],
    [S1,S1,S2,S1,S3,S1,S1,S1,S1,S1,S1,S1,S1,S3,S1,S2],
    [S2,S1,S1,S1,S1,S1,S3,S1,S2,S1,S1,S3,S1,S1,S1,S1],
    [S1,S1,S3,S2,S1,S1,S1,S1,S1,S1,S2,S1,S1,S1,S2,S1],
    [S1,S2,S1,S1,S1,S2,S1,S3,S1,S1,S1,S1,S3,S1,S1,S1],
]
make_image(floor_data, f"{base}/floor.png")

# === PORTE FERMÉE ===
W  = (120, 80, 40)   # Bois
W2 = (100, 65, 30)   # Bois foncé
W3 = (140, 95, 50)   # Bois clair
M  = (80, 80, 80)    # Métal
Lk = (200, 50, 50)   # Serrure rouge (verrouillé)

door_closed = [
    [K, K, K, K, K, K, K, K, K, K, K, K, K, K, K, K],
    [K, W, W, W2,W, W, W, W, W, W, W, W2,W, W, W, K],
    [K, W, W3,W, W, W, W2,W, W, W3,W, W, W, W3,W, K],
    [K, W, W, W, W, W3,W, W, W, W, W, W, W3,W, W, K],
    [K, W2,W, W, W, W, W, W, W, W, W, W, W, W, W2,K],
    [K, W, W, W3,W, W, W, W, W, W, W3,W, W, W, W, K],
    [K, W, W, W, W, W, W, W, W, W, W, W, W, W, W, K],
    [K, W, W, W, W, W, W, W, W, W, W, W, W, W, W, K],
    [K, W, W, W2,W, W, W, W, W, W, W, W2,W, W, W, K],
    [K, W, W, W, W, W, W, W, W, K, K, K, W, W, W, K],
    [K, W, W3,W, W, W, W, W, W, K,Lk,K, W, W3,W, K],
    [K, W, W, W, W, W, W, W, W, K, K, K, W, W, W, K],
    [K, W, W, W, W, W3,W, W, W, W, W, W, W, W, W, K],
    [K, W2,W, W, W, W, W, W2,W, W, W, W, W, W, W2,K],
    [K, W, W, W, W, W, W, W, W, W, W, W, W, W, W, K],
    [K, K, K, K, K, K, K, K, K, K, K, K, K, K, K, K],
]
make_image(door_closed, f"{base}/door_closed.png")

# === PORTE OUVERTE ===
Gn = (50, 50, 50)  # Fond sombre (passage)
door_open = [
    [K, K, K, K, K, K, K, K, K, K, K, K, K, K, K, K],
    [K, W, W2,W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W2,W, K],
    [K, W, W, W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W, W, K],
    [K, W2,W, W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W, W2,K],
    [K, W, W, W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W, W, K],
    [K, W, W3,W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W3,W, K],
    [K, W, W, W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W, W, K],
    [K, W, W, W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W, W, K],
    [K, W, W2,W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W2,W, K],
    [K, W, W, W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W, W, K],
    [K, W, W, W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W, W, K],
    [K, W, W3,W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W3,W, K],
    [K, W, W, W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W, W, K],
    [K, W2,W, W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W, W2,K],
    [K, W, W, W, Gn,Gn,Gn,Gn,Gn,Gn,Gn,Gn,W, W, W, K],
    [K, K, K, K, K, K, K, K, K, K, K, K, K, K, K, K],
]
make_image(door_open, f"{base}/door_open.png")

# === COFFRE FERMÉ ===
C1 = (140, 90, 40)   # Bois coffre
C2 = (110, 70, 30)   # Bois foncé
C3 = (160, 110, 55)  # Bois clair
Ml = (180, 160, 50)  # Métal doré

chest_closed = [
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, K, K, K, K, K, K, K, K, K, K, T, T, T],
    [T, T, K, C3,C1,C1,C1,C1,C1,C1,C1,C1,C3,K, T, T],
    [T, T, K, C1,C1,C2,C1,C1,C1,C2,C1,C1,C1,K, T, T],
    [T, T, K, Ml,Ml,Ml,Ml,Ml,Ml,Ml,Ml,Ml,Ml,K, T, T],
    [T, T, K, C1,C1,C1,C1,Ml,C1,C1,C1,C1,C1,K, T, T],
    [T, T, K, C1,C2,C1,C1,Ml,C1,C1,C2,C1,C1,K, T, T],
    [T, T, K, C1,C1,C1,K, K, K, C1,C1,C1,C1,K, T, T],
    [T, T, K, C1,C1,C1,K,Ml,K, C1,C1,C1,C2,K, T, T],
    [T, T, K, C2,C1,C1,K, K, K, C1,C1,C1,C1,K, T, T],
    [T, T, K, C1,C1,C1,C1,C1,C1,C1,C2,C1,C1,K, T, T],
    [T, T, T, K, K, K, K, K, K, K, K, K, K, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
]
make_image(chest_closed, f"{base}/chest_closed.png")

# === COFFRE OUVERT ===
chest_open = [
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, K, K, K, K, K, K, K, K, K, K, K, K, T, T],
    [T, T, K, C2,C3,C1,C1,C1,C1,C1,C1,C3,C2,K, T, T],
    [T, T, T, K, C1,C1,C2,C1,C2,C1,C1,K, T, T, T, T],
    [T, T, T, T, K, K, K, K, K, K, K, T, T, T, T, T],
    [T, T, K, C3,C1,C1,C1,C1,C1,C1,C1,C1,C3,K, T, T],
    [T, T, K, Ml,Ml,Ml,Ml,Ml,Ml,Ml,Ml,Ml,Ml,K, T, T],
    [T, T, K, C1,C1,C1,C1,C1,C1,C1,C1,C1,C1,K, T, T],
    [T, T, K, C1,C2,C1,C1,C1,C1,C1,C2,C1,C1,K, T, T],
    [T, T, K, C1,C1,C1,C1,C1,C1,C1,C1,C1,C1,K, T, T],
    [T, T, K, C1,C1,C1,C1,C1,C1,C1,C1,C1,C2,K, T, T],
    [T, T, K, C2,C1,C1,C1,C1,C1,C1,C1,C1,C1,K, T, T],
    [T, T, K, C1,C1,C1,C1,C1,C1,C1,C2,C1,C1,K, T, T],
    [T, T, T, K, K, K, K, K, K, K, K, K, K, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
]
make_image(chest_open, f"{base}/chest_open.png")

# === CLÉ ===
Yl = (240, 200, 50)
Yd = (200, 165, 30)

key_data = [
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, K, K, K, K, T, T, T, T, T, T],
    [T, T, T, T, T, K, Yl,Yl,Yl,Yl,K, T, T, T, T, T],
    [T, T, T, T, T, K, Yl,K, K, Yl,K, T, T, T, T, T],
    [T, T, T, T, T, K, Yl,K, K, Yl,K, T, T, T, T, T],
    [T, T, T, T, T, K, Yl,Yl,Yl,Yl,K, T, T, T, T, T],
    [T, T, T, T, T, T, K, Yl,Yl,K, T, T, T, T, T, T],
    [T, T, T, T, T, T, K, Yl,Yl,K, T, T, T, T, T, T],
    [T, T, T, T, T, T, K, Yl,Yl,K, K, T, T, T, T, T],
    [T, T, T, T, T, T, K, Yl,Yl,Yl,K, T, T, T, T, T],
    [T, T, T, T, T, T, K, Yl,Yl,K, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, K, K, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
]
make_image(key_data, f"{base}/key.png")

# === BOULE DE FEU (8x8 scaled) ===
O  = (255, 160, 30)   # Orange
R  = (255, 60, 20)    # Rouge
Yw = (255, 240, 100)  # Jaune vif

fireball_data = [
    [T, T, T, T, T, T, T, T],
    [T, T, T, R, R, T, T, T],
    [T, T, R, O, O, R, T, T],
    [T, R, O, Yw,Yw,O, R, T],
    [T, R, O, Yw,Yw,O, R, T],
    [T, T, R, O, O, R, T, T],
    [T, T, T, R, R, T, T, T],
    [T, T, T, T, T, T, T, T],
]
make_image(fireball_data, f"{base}/fireball.png")

# === ENNEMI (slime vert, 16x16) ===
E1 = (80, 180, 60)    # Vert slime
E2 = (60, 140, 45)    # Vert foncé
E3 = (100, 210, 80)   # Vert clair
Ew = (255, 255, 255)  # Blanc yeux
Ep = (30, 30, 30)     # Pupille

enemy_idle = [
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, K, K, K, K, K, K, T, T, T, T, T],
    [T, T, T, T, K, E3,E1,E1,E1,E1,E3,K, T, T, T, T],
    [T, T, T, K, E1,E1,E1,E1,E1,E1,E1,E1,K, T, T, T],
    [T, T, K, E1,E1,E1,E1,E1,E1,E1,E1,E1,E1,K, T, T],
    [T, T, K, E1,Ew,Ew,E1,E1,E1,Ew,Ew,E1,E1,K, T, T],
    [T, T, K, E1,Ew,Ep,E1,E1,E1,Ew,Ep,E1,E1,K, T, T],
    [T, T, K, E1,E1,E1,E1,E1,E1,E1,E1,E1,E1,K, T, T],
    [T, T, K, E2,E1,E1,E1,E1,E1,E1,E1,E1,E2,K, T, T],
    [T, T, K, E2,E1,E1,E1,E1,E1,E1,E1,E1,E2,K, T, T],
    [T, T, T, K, E2,E1,E1,E1,E1,E1,E1,E2,K, T, T, T],
    [T, T, T, T, K, K, E2,E2,E2,E2,K, K, T, T, T, T],
    [T, T, T, T, T, T, K, K, K, K, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
]
make_image(enemy_idle, f"{base}/enemy.png")

# === ENNEMI frame 2 (squished) ===
enemy_walk = [
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
    [T, T, T, T, K, K, K, K, K, K, K, K, T, T, T, T],
    [T, T, T, K, E3,E1,E1,E1,E1,E1,E1,E3,K, T, T, T],
    [T, T, K, E1,E1,E1,E1,E1,E1,E1,E1,E1,E1,K, T, T],
    [T, K, E1,E1,Ew,Ew,E1,E1,E1,Ew,Ew,E1,E1,E1,K, T],
    [T, K, E1,E1,Ew,Ep,E1,E1,E1,Ew,Ep,E1,E1,E1,K, T],
    [T, K, E2,E1,E1,E1,E1,E1,E1,E1,E1,E1,E1,E2,K, T],
    [T, K, E2,E1,E1,E1,E1,E1,E1,E1,E1,E1,E1,E2,K, T],
    [T, T, K, E2,E1,E1,E1,E1,E1,E1,E1,E1,E2,K, T, T],
    [T, T, T, K, K, E2,E2,E2,E2,E2,E2,K, K, T, T, T],
    [T, T, T, T, T, K, K, K, K, K, K, T, T, T, T, T],
    [T, T, T, T, T, T, T, T, T, T, T, T, T, T, T, T],
]
make_image(enemy_walk, f"{base}/enemy_walk.png")

print("\nTous les sprites générés !")
