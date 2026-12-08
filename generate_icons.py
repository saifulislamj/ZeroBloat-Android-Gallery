import os
from PIL import Image, ImageDraw, ImageFont

base = r"C:\Users\John\Desktop\Testing\ZeroBloat_Android_Gallery\res"
densities = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}

S = 512
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# 1. Deep Amber-Slate Circular Badge (visually distinct from Fast Launcher's Cyan Octagon)
draw.ellipse([20, 20, S - 20, S - 20], fill=(15, 23, 42, 255), outline=(245, 158, 11, 255), width=16)

# 2. Inner Teal Photo Frame
fx1, fy1, fx2, fy2 = 128, 92, 384, 304
draw.rounded_rectangle([fx1, fy1, fx2, fy2], radius=28, fill=(13, 148, 136, 255), outline=(254, 240, 138, 255), width=8)

# Sun & Mountains inside frame
draw.ellipse([292, 126, 344, 178], fill=(250, 204, 21, 255))
draw.polygon([(142, 290), (222, 180), (288, 252), (324, 214), (370, 290)], fill=(153, 246, 228, 255))

# 3. Crisp "SAIF" and "GALLERY" text
def load_font(size):
    for p in [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

f_main = load_font(86)
f_sub = load_font(42)

t1 = "SAIF"
b1 = draw.textbbox((0, 0), t1, font=f_main)
w1 = b1[2] - b1[0]
draw.text(((S - w1) / 2, 322), t1, font=f_main, fill=(255, 255, 255, 255))

t2 = "GALLERY"
b2 = draw.textbbox((0, 0), t2, font=f_sub)
w2 = b2[2] - b2[0]
draw.text(((S - w2) / 2, 416), t2, font=f_sub, fill=(251, 191, 36, 255))

for folder, px in densities.items():
    dpath = os.path.join(base, folder)
    os.makedirs(dpath, exist_ok=True)
    resized = img.resize((px, px), Image.LANCZOS)
    resized.save(os.path.join(dpath, "ic_launcher.png"), "PNG")
    print(f"Generated {folder}/ic_launcher.png ({px}x{px})")
