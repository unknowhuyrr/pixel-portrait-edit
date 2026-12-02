from PIL import Image, ImageDraw
import random
import math

INPUT = "aman.jpeg"
OUTPUT = "dot_portrait.gif"

# Open original photo
img = Image.open(INPUT).convert("RGB")

# Square crop
w, h = img.size
side = min(w, h)

left = (w - side) // 2
top = (h - side) // 2

img = img.crop((left, top, left + side, top + side))
img = img.resize((700, 700), Image.Resampling.LANCZOS)

# Create coloured dot points
points = []

for y in range(2, 698, 4):
    for x in range(2, 698, 4):

        r, g, b = img.getpixel((x, y))

        # Skip pure/near-white background
        brightness = (r + g + b) / 3

        if brightness > 242:
            continue

        points.append((x, y, (r, g, b)))

# Random reveal
random.seed(12)
random.shuffle(points)

frames = []

total = len(points)
frame_count = 100

for frame_no in range(frame_count):

    progress = (frame_no + 1) / frame_count

    # Smooth acceleration
    amount = int(total * (progress ** 1.15))

    frame = Image.new("RGB", (700, 700), (5, 5, 5))
    draw = ImageDraw.Draw(frame)

    for x, y, colour in points[:amount]:

        # Small clean dot
        radius = 1

        draw.ellipse(
            (x - radius, y - radius,
             x + radius, y + radius),
            fill=colour
        )

    frames.append(frame)

# Hold final portrait
for _ in range(15):
    frames.append(frames[-1].copy())

# Save GIF
frames[0].save(
    OUTPUT,
    save_all=True,
    append_images=frames[1:],
    duration=90,
    loop=0,
    optimize=False
)

print("Smooth colourful portrait created:", OUTPUT)
