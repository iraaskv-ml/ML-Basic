"""Класс видео файла"""

from media import MediaFile


class VideoFile(MediaFile):
    """Медиафайл с видео """

    def __init__(self, name, size, date_created, owner, time, file_path, codec):
        super().__init__(name, size, date_created, owner, file_path)

        self.time = time
        self.codec = codec
