from PIL import Image, ImageDraw, ImageFont

def get_font(size=92):
    """Return a bold font at the given size, with fallbacks."""
    try:
        return ImageFont.truetype("DejaVuSans-Bold.ttf", size)  # Bold, bundled with Pillow
    except IOError:
        try:
            return ImageFont.truetype("arialbd.ttf", size)  # Arial Bold (Windows/Linux/Mac)
        except IOError:
            return ImageFont.load_default()  # Tiny fallback

def generate_puzzle_thumbnail(state, filename="thumbnail.png"):
    # YouTube recommended thumbnail size
    width, height = 1280, 720
    img = Image.new("RGB", (width, height), color=(20, 20, 20))  # Dark background
    draw = ImageDraw.Draw(img)

    # Grid settings
    grid_size = 3
    tile_size = height // grid_size - 10  # Fill most of thumbnail height
    start_x = (width - (grid_size * tile_size)) // 2
    start_y = (height - (grid_size * tile_size)) // 2

    # Use bold font at 92px
    font = get_font(92)

    # Dark theme palette
    colors = [
        (45, 52, 54),   # dark gray
        (9, 132, 227),  # blue
        (0, 184, 148),  # teal
        (255, 118, 117),# red
        (253, 203, 110),# yellow
        (214, 48, 49),  # crimson
        (232, 67, 147), # pink
        (108, 92, 231), # purple
        (178, 190, 195) # silver
    ]

    for i, num in enumerate(state):
        x = start_x + (i % grid_size) * tile_size
        y = start_y + (i // grid_size) * tile_size

        # Tile background (including 0)
        draw.rectangle([x, y, x + tile_size, y + tile_size],
                       fill=colors[num % len(colors)], outline="white", width=6)

        # Draw number in the center (92px bold font)
        text = str(num)
        bbox = draw.textbbox((0, 0), text, font=font)
        text_w, text_h = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text((x + (tile_size - text_w) // 2, y + (tile_size - text_h) // 2),
                  text, fill="white", font=font)

    img.save(filename)
    return filename


# Example usage
generate_puzzle_thumbnail([5,2,0,3,8,4,7,6,1], "images/puzzle_thumbnail_dark.png")
