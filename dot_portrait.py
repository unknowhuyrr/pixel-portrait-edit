from PIL import Image, ImageOps, ImageEnhance
import math

INPUT = "aman.jpeg"
OUTPUT = "dot_portrait.png"

# Load photo
img = Image.open(INPUT).convert("RGB")

# Crop to portrait
w, h = img.size
side = min(w, h)
left = (w - side) // 2
top = max(0, (h - side) // 2)

img = img.crop((left, top, left + side, top + side))
img = img.resize((700, 700))

# Convert to grayscale
gray = ImageOps.grayscale(img)

# Improve contrast
gray = ImageEnhance.Contrast(gray).enhance(1.5)

# Create dark background
canvas = Image.new("RGB", (700, 700), "black")

# Dot settings
dot_size = 3
gap = 7

pixels = gray.load()

for y in range(0, 700, gap):
    for x in range(0, 700, gap):

        brightness = pixels[x, y]

        # Darker areas = bigger/brighter dots
        radius = int((255 - brightness) / 255 * dot_size)

        if radius > 0:
            for dy in range(-radius, radius + 1):
                for dx in range(-radius, radius + 1):

                    if dx * dx + dy * dy <= radius * radius:
                        px = x + dx
                        py = y + dy

                        if 0 <= px < 700 and 0 <= py < 700:
                            canvas.putpixel((px, py), (255, 255, 255))

canvas.save(OUTPUT)

print("Done!")
print("Created:", OUTPUT)
