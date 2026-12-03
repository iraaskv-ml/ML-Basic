from audio import AudioFile
from video import VideoFile
from image import ImageFile
from storage import CloudStorage, S3Storage, RemoteServerStorage

# Создание файлов
audio = AudioFile(
        name="song.mp3",
        size=5_000_000,
        owner="Anna",
        date_created='01/01/2026',
        file_path="audio/song.mp3",
        codec="MP3"
        )

video = VideoFile(
    name="lesson.mp4",
    size=120_000_000,
    date_created='01/01/2026',
    owner="Irina",
    file_path="video/lesson.mp4",
    time=900,
    codec="H.264"
)

image = ImageFile(
    name="photo.jpg",
    size=3_500_000,
    date_created='01/01/2026',
    owner="Max",
    file_path="photo/photo.jpg",
    width=4000,
    height=3000,
    image_format="jpg"
)

media_files = [audio, video, image]

print("Строковое представление (__str__):")
for media in media_files:
    print(media)

# Обновление файлов
image.update("best_photo.jpg")
print("\nПоменяли имя файла:")
print(image)

# Конвертация формата
audio.convert_to("WAV")
print("\nПоменяли формат файла:")
print(audio.codec)

# Создаём удалённый сервер
server = RemoteServerStorage(host="files.example.com", username="admin", protocol="sftp")
# Выгружаем файл на сервер
audio.upload_to(server, audio.file_path, audio.file_path)
# Проверяем загрузку
audio.exists_in(server)

# Сохранение файла в другое место
video.save("/media/backup/lesson.mp4")

# Удаление файлов
audio.delete()
image.delete()
video.delete()

