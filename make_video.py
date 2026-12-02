from PIL import Image, ImageDraw, ImageFont, ImageFilter
import subprocess
import os
import imageio_ffmpeg

GIF = "dot_portrait.gif"
OUTPUT = "aman_portrait_reel.mp4"

WIDTH = 1080
HEIGHT = 1920
FPS = 30

TEMP_DIR = "video_frames"
os.makedirs(TEMP_DIR, exist_ok=True)

# ---------- FONT ----------
font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
bold_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(size, bold=False):
    path = bold_path if bold else font_path
    return ImageFont.truetype(path, size)

# ---------- LOAD GIF ----------
gif = Image.open(GIF)

gif_frames = []

try:
    while True:
        frame = gif.convert("RGBA").resize(
            (700, 700),
            Image.Resampling.LANCZOS
        )
        gif_frames.append(frame.copy())
        gif.seek(gif.tell() + 1)
except EOFError:
    pass

if not gif_frames:
    raise Exception("dot_portrait.gif not found or empty.")

# ---------- VIDEO TIMELINE ----------
total_seconds = 9
total_frames = FPS * total_seconds

for i in range(total_frames):

    t = i / FPS

    # Dark background
    canvas = Image.new(
        "RGB",
        (WIDTH, HEIGHT),
        (5, 5, 8)
    )

    draw = ImageDraw.Draw(canvas)

    # ---------- INTRO ----------
    if t < 2.0:

        draw.text(
            (WIDTH // 2, 720),
            "CREATING",
            font=font(82, True),
            fill=(255, 255, 255),
            anchor="mm"
        )

        draw.text(
            (WIDTH // 2, 820),
            "YOUR PORTRAIT",
            font=font(48),
            fill=(170, 170, 170),
            anchor="mm"
        )

        dots = "." * (int(t * 3) % 4)

        draw.text(
            (WIDTH // 2, 940),
            "PROCESSING" + dots,
            font=font(32),
            fill=(130, 130, 130),
            anchor="mm"
        )

    # ---------- PORTRAIT REVEAL ----------
    else:

        reveal_time = t - 2.0

        index = int(
            (reveal_time / 7.0) * len(gif_frames)
        )

        index = max(
            0,
            min(index, len(gif_frames) - 1)
        )

        portrait = gif_frames[index]

        # Slight zoom
        zoom = 1.0 + min(
            reveal_time / 7.0,
            1.0
        ) * 0.06

        size = int(700 * zoom)

        portrait = portrait.resize(
            (size, size),
            Image.Resampling.LANCZOS
        )

        x = (WIDTH - size) // 2
        y = 520 - (size - 700) // 2

        # Soft glow
        glow = Image.new(
            "RGBA",
            (WIDTH, HEIGHT),
            (0, 0, 0, 0)
        )

        glow_box = Image.new(
            "RGBA",
            (size, size),
            (255, 255, 255, 30)
        )

        glow_box = glow_box.filter(
            ImageFilter.GaussianBlur(35)
        )

        glow.alpha_composite(
            glow_box,
            (x, y)
        )

        canvas = Image.alpha_composite(
            canvas.convert("RGBA"),
            glow
        )

        canvas.alpha_composite(
            portrait,
            (x, y)
        )

        draw = ImageDraw.Draw(canvas)

        # Final name
        if reveal_time > 6.2:

            draw.text(
                (WIDTH // 2, 1350),
                "AMAN",
                font=font(70, True),
                fill=(255, 255, 255),
                anchor="mm"
            )

            draw.text(
                (WIDTH // 2, 1430),
                "PIXEL PORTRAIT",
                font=font(28),
                fill=(150, 150, 150),
                anchor="mm"
            )

    # Save frame
    frame_path = os.path.join(
        TEMP_DIR,
        f"frame_{i:04d}.png"
    )

    canvas.convert("RGB").save(frame_path)

# ---------- CREATE MP4 ----------
ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

input_pattern = os.path.join(
    TEMP_DIR,
    "frame_%04d.png"
)

command = [
    ffmpeg,
    "-y",
    "-framerate", str(FPS),
    "-i", input_pattern,
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "-crf", "18",
    "-preset", "medium",
    OUTPUT
]

subprocess.run(command, check=True)

print(
    "FINAL VIDEO CREATED:",
    OUTPUT
)
