from app.utils.cache.image_cache import ImageCache
from PySide6.QtCore import QThread, Signal


class ThumbnailWorker(QThread):
    loaded = Signal(int, str)

    def __init__(self, file_id, path):
        super().__init__()
        self.file_id = file_id
        self.path = path
        self.cache = ImageCache()

    def run(self):
        thumb = self.cache.get_thumbnail(self.path)
        self.loaded.emit(self.file_id, thumb)
