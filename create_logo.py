from PIL import Image, ImageDraw

def create_logo():
    # Create a 256x256 image with a transparent background
    size = (256, 256)
    image = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    # Draw a professional looking shape (e.g., a stylized 'N' or a shield)
    # Background circle
    draw.ellipse([20, 20, 236, 236], fill="#1f538d")

    # Draw a white checkmark or something professional
    draw.polygon([(60, 130), (110, 180), (200, 80), (180, 60), (110, 140), (80, 110)], fill="white")

    image.save("logo.png")
    image.save("logo.ico", format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (32, 32)])

if __name__ == "__main__":
    create_logo()
