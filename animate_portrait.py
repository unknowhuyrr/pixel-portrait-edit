from PIL import Image
import random

INPUT = "aman.jpeg"
OUTPUT = "dot_portrait.gif"

img = Image.open(INPUT).convert("RGB")

# Square crop
w, h = img.size
side = min(w, h)
left = (w - side) // 2
top = max(0, (h - side) // 2)

img = img.crop((left, top, left + side, top + side))
img = img.resize((700, 700))

pixels = img.load()

points = []

# Create coloured dots from the original photo
for y in range(0, 700, 5):
    for x in range(0, 700, 5):
        r, g, b = pixels[x, y]

        # Ignore almost-white background
        if r > 245 and g > 245 and b > 245:
            continue

        points.append((x, y, (r, g, b)))

# Random reveal order
random.seed(7)
random.shuffle(points)

frames = []
total = len(points)
frame_count = 50

for frame_no in range(frame_count):

    frame = Image.new("RGB", (700, 700), "black")
    draw = frame.load()

    amount = int(total * ((frame_no + 1) / frame_count))

    for x, y, colour in points[:amount]:

        for dx in range(-2, 3):
            for dy in range(-2, 3):

                px = x + dx
                py = y + dy

                if 0 <= px < 700 and 0 <= py < 700:
                    draw[px, py] = colour

    frames.append(frame)

# Hold final colourful portrait
for _ in range(10):
    frames.append(frames[-1].copy())

frames[0].save(
    OUTPUT,
    save_all=True,
    append_images=frames[1:],
    duration=65,
    loop=0
)

print("Colourful animation created:", OUTPUT)
