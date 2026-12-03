class Storage():
    """Базовый интерфейс для всех хранилищ."""

    def upload(self, local_path, remote_path):
        """Загружает файл в хранилище."""

    def download(self, remote_path, local_path):
        """Скачивает файл из хранилища."""

    def delete(self, remote_path):
        """Удаляет файл из хранилища."""

class CloudStorage(Storage):
    """Базовый класс облачного хранилища."""

    def __init__(self, provider, container_name):
        self.provider = provider
        self.container_name = container_name



class S3Storage(CloudStorage):
    """S3Storage — S3-совместимое хранилище"""

    def __init__(self, bucket_name, region):
        super().__init__(
            provider="S3-compatible",
            container_name=bucket_name
        )

        self.bucket_name = bucket_name
        self.region = region

    def upload(self, local_path, remote_path):
        """Загружает файл в S3-бакет."""

    def download(self, remote_path, local_path):
        """Скачивает объект из S3."""

    def delete(self, remote_path):
        """Удаляет объект из S3."""

    def exists(self, remote_path):
        """Проверяет наличие объекта в S3."""


class RemoteServerStorage(Storage):
    """RemoteServerStorage — удалённый сервер"""

    def __init__(self,host, username, protocol = "sftp"):
        self.host = host
        self.username = username
        self.protocol = protocol

    def upload(self, local_path, remote_path):
        """Передаёт файл на удалённый сервер."""

    def download(self, remote_path, local_path):
        """Скачивает файл с удалённого сервера."""

    def delete(self, remote_path):
        """Удаляет файл на удалённом сервере."""

    def exists(self, remote_path):
        """Проверяет наличие файла на сервере."""
