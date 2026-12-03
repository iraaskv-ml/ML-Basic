"""Класс фото файла"""

from media import MediaFile


class ImageFile(MediaFile):
    """Медиафайл с фото"""

    def __init__(self, name, size, date_created, owner, file_path, width, height, image_format):
        super().__init__(name, size, date_created, owner, file_path)

        self.width = width
        self.height = height
        self.image_format = image_format

    @property
    def resolution(self) -> str:
        return f"{self.width}x{self.height}"

