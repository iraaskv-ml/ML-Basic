"""Базовый класс для всех типов медиафайлов"""
from storage import Storage

class MediaFile:
    """Общие свойства и поведение медиа файлов"""

    def __init__(self, name, size, date_created, owner, file_path):
        self.name = name
        self.size = size
        self.date_created = date_created
        self.owner = owner
        self.file_path = file_path

    def save(self, path):
        """Сохраняет файл в указанную директорию path"""
        pass

    def update(self, new_name):
        """Обновляет имя файла"""
        self.name = new_name

    def delete(self):
        """Удаляет файл"""

    def upload_to(self, storage, local_path, destination):
        """Загружает файл в выбранное хранилище."""
        remote_path = destination
        storage.upload(local_path, remote_path)

    def download_from(self,storage, local_path):
        """Скачивает файл из выбранного хранилища."""
        storage.download(self.file_path, local_path)

    def delete_from(self, storage):
        """Удаляет файл из выбранного хранилища."""
        storage.delete(self.file_path)

    def exists_in(self, storage):
        """Проверяет наличие файла в хранилище."""
        return storage.exists(self.file_path)

    # Магические методы
    def __str__(self):
        return f"{type(self).__name__}: {self.name} ({self.size} байт)"

    def __len__(self):
        return self.size

