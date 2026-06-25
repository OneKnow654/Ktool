import os

from app.utils.thumbnail import generate_thumbnail


class ImageCache:
    def __init__(self, cache_dir="storage/.thumb_cache"):
        self.cache_dir = cache_dir

    def get_thumbnail(self, image_path: str):
        if not image_path:
            return None

        filename = os.path.basename(image_path)
        cache_path = os.path.join(self.cache_dir, filename + ".jpg")

        if os.path.exists(cache_path):
            return cache_path

        return generate_thumbnail(image_path, cache_path)
