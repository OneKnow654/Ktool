import imagehash
from PIL import Image


def generate_hash(image_path: str):
    try:
        img = Image.open(image_path)
        return str(imagehash.average_hash(img))
    except Exception:
        return None
