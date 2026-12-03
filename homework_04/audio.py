"""Класс аудиофайла"""

from media import MediaFile


class AudioFile(MediaFile):
    """Звуковой Медиафайл"""

    def __init__(self, name, size, date_created, owner, file_path, codec):
        super().__init__(name, size, date_created, owner, file_path)

        self.codec = codec

    def convert_to(self, new_format):
        """Конвертирует медиафайл в указанный формат"""
        self.codec = new_format
