from PIL import Image
import os

SCALE = 4
base = "/Users/loicdescotte/dev/ai/sprites"
T = None

def make_image(data, filename):
    w, h = len(data[0]), len(data)
    img = Image.new("RGBA", (w*SCALE, h*SCALE), (0,0,0,0))
    for y, row in enumerate(data):
        for x, color in enumerate(row):
            if color is not None:
                img.paste(color+(255,), (x*SCALE, y*SCALE, x*SCALE+SCALE, y*SCALE+SCALE))
    img.save(filename)
    print(f"  {os.path.basename(filename)}")

# === TROU (pit) ===
D0=(10,8,10); D1=(30,25,35); D2=(55,50,60); D3=(80,75,85); D4=(110,105,115)
pit = [
    [D4,D4,D3,D3,D3,D3,D3,D3,D3,D3,D3,D3,D3,D3,D4,D4],
    [D4,D3,D3,D2,D2,D2,D2,D2,D2,D2,D2,D2,D2,D3,D3,D4],
    [D3,D3,D2,D1,D1,D1,D1,D1,D1,D1,D1,D1,D2,D2,D3,D3],
    [D3,D2,D1,D0,D0,D0,D0,D0,D0,D0,D0,D0,D1,D2,D2,D3],
    [D3,D2,D1,D0,D0,D0,D0,D0,D0,D0,D0,D0,D0,D1,D2,D3],
    [D3,D2,D1,D0,D0,D0,D0,D0,D0,D0,D0,D0,D0,D1,D2,D3],
    [D3,D2,D1,D0,D0,D0,D0,D0,D0,D0,D0,D0,D0,D1,D2,D3],
    [D3,D2,D1,D0,D0,D0,D0,D0,D0,D0,D0,D0,D0,D1,D2,D3],
    [D3,D2,D1,D0,D0,D0,D0,D0,D0,D0,D0,D0,D0,D1,D2,D3],
    [D3,D2,D1,D0,D0,D0,D0,D0,D0,D0,D0,D0,D0,D1,D2,D3],
    [D3,D2,D1,D0,D0,D0,D0,D0,D0,D0,D0,D0,D0,D1,D2,D3],
    [D3,D2,D1,D0,D0,D0,D0,D0,D0,D0,D0,D0,D1,D1,D2,D3],
    [D3,D2,D2,D1,D1,D0,D0,D0,D0,D0,D0,D1,D1,D2,D2,D3],
    [D3,D3,D2,D2,D1,D1,D1,D1,D1,D1,D1,D1,D2,D2,D3,D3],
    [D4,D3,D3,D2,D2,D2,D2,D2,D2,D2,D2,D2,D2,D3,D3,D4],
    [D4,D4,D3,D3,D3,D3,D3,D3,D3,D3,D3,D3,D3,D3,D4,D4],
]
make_image(pit, f"{base}/pit.png")

# === FÉE (fairy) ===
Fw=(255,255,255); Fs=(220,200,255); Fg=(100,220,180); Fy=(255,240,80)
Fp=(220,160,230); Fb=(160,100,220); Fk=(50,30,60); Fr=(255,120,160); Fh=(180,140,90)
fairy = [
    [T,  T,  T,  T,  T,  T,  Fy, Fy, T,  T,  T,  T,  T,  T,  T,  T ],
    [T,  T,  T,  T,  T,  Fy, Fg, Fg, Fy, T,  T,  T,  T,  T,  T,  T ],
    [T,  T,  Fp, Fp, Fb, T,  Fk, Fk, T,  Fb, Fp, Fp, T,  T,  T,  T ],
    [T,  Fp, Fp, Fb, Fb, Fk, Fh, Fh, Fh, Fk, Fb, Fp, Fp, T,  T,  T ],
    [T,  Fp, Fp, Fb, Fk, Fs, Fs, Fs, Fs, Fs, Fk, Fb, Fp, T,  T,  T ],
    [T,  T,  Fp, Fp, Fk, Fs, Fr, Fw, Fw, Fr, Fk, Fp, T,  T,  T,  T ],
    [T,  T,  T,  T,  Fk, Fs, Fw, Fw, Fw, Fw, Fk, T,  T,  T,  T,  T ],
    [T,  T,  T,  T,  Fk, Fs, Fs, Fk, Fk, Fs, Fk, T,  T,  T,  T,  T ],
    [T,  T,  T,  T,  T,  Fk, Fs, Fs, Fs, Fk, T,  T,  T,  T,  T,  T ],
    [T,  T,  T,  T,  Fy, Fg, Fg, Fs, Fg, Fg, Fy, T,  T,  T,  T,  T ],
    [T,  T,  T,  Fy, Fg, Fg, Fg, Fg, Fg, Fg, Fg, Fy, T,  T,  T,  T ],
    [T,  T,  Fy, Fg, Fg, T,  T,  T,  T,  T,  Fg, Fg, Fy, T,  T,  T ],
    [T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T ],
    [T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T ],
    [T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T ],
    [T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T,  T ],
]
make_image(fairy, f"{base}/fairy.png")
print("Sprites OK!")
