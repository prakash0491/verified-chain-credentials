import qrcode
import os
from PIL import Image

# container path
CERT_DIR = "/app/certificates"


def generate_qr(data: str, filename: str) -> str:

    os.makedirs(CERT_DIR, exist_ok=True)

    file_path = os.path.join(CERT_DIR, f"{filename}.png")

    # create QR image
    img = qrcode.make(data)

    # explicitly convert to PIL Image (fixes Pylance)
    if not isinstance(img, Image.Image):
        img = img.get_image()

    img.save(file_path)

    print(f"✅ QR created: {file_path}")

    return file_path