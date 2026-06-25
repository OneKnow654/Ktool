import os

from PIL import Image

THUMB_SIZE = (200, 200)


def generate_thumbnail(src_path: str, cache_path: str):
    try:
        os.makedirs(os.path.dirname(cache_path), exist_ok=True)

        img = Image.open(src_path)
        img.thumbnail(THUMB_SIZE)
        img.save(cache_path, "JPEG", quality=85)

        return cache_path

    except Exception:
        return None
