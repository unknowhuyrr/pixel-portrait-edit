from PIL import Image
import random

INPUT = "dot_portrait.png"
OUTPUT = "dot_portrait.gif"

img = Image.open(INPUT).convert("RGB")
width, height = img.size

# Find all white-dot pixels
pixels = img.load()
points = []

for y in range(0, height, 3):
    for x in range(0, width, 3):
        r, g, b = pixels[x, y]

        if r > 180 and g > 180 and b > 180:
            points.append((x, y))

# Random order = dots appear gradually
random.seed(7)
random.shuffle(points)

frames = []
total = len(points)
frame_count = 45

for frame_no in range(frame_count):
    frame = Image.new("RGB", (width, height), "black")
    draw = frame.load()

    amount = int(total * ((frame_no + 1) / frame_count))

    for x, y in points[:amount]:
        # small white dot
        for dx in range(-1, 2):
            for dy in range(-1, 2):
                px = x + dx
                py = y + dy

                if 0 <= px < width and 0 <= py < height:
                    draw[px, py] = (255, 255, 255)

    frames.append(frame)

# Hold the final portrait for a moment
for _ in range(8):
    frames.append(frames[-1].copy())

frames[0].save(
    OUTPUT,
    save_all=True,
    append_images=frames[1:],
    duration=70,
    loop=0
)

print("Animation created:", OUTPUT)
