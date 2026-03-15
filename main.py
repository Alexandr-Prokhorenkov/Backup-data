from config import GROUP_FOLDER
from src.clients.cataas_client import CataasClient
from src.clients.yandex_disk_client import YandexDiskClient
from src.services.backup_service import BackupService


def main() -> None:
    text = input("Введите текст для картинки: ").strip()
    token = input("Введите OAuth-токен Яндекс.Диска: ").strip()

    if not text:
        print("Ошибка: текст для картинки не должен быть пустым.")
        return

    if not token:
        print("Ошибка: токен не должен быть пустым.")
        return

    try:
        cataas_client = CataasClient()
        yandex_disk_client = YandexDiskClient(token)
        backup_service = BackupService(cataas_client, yandex_disk_client)

        image_filename, json_filename = backup_service.backup_cat_image(text)

        print("Готово.")
        print(f"Папка на Яндекс.Диске: {GROUP_FOLDER}")
        print(f"Загружен файл: {image_filename}")
        print(f"Загружен JSON: {json_filename}")

    except Exception as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()