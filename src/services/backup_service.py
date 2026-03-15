from config import GROUP_FOLDER, JSON_FILE_NAME
from src.clients.cataas_client import CataasClient
from src.clients.yandex_disk_client import YandexDiskClient
from src.models.file_info import FileInfo
from src.utils.file_utils import sanitize_filename
from src.utils.json_utils import bytes_to_json, json_to_bytes


class BackupService:
    def __init__(
        self,
        cataas_client: CataasClient,
        yandex_disk_client: YandexDiskClient,
    ) -> None:
        self.cataas_client = cataas_client
        self.yandex_disk_client = yandex_disk_client

    def backup_cat_image(self, text: str) -> tuple[str, str]:
        self._ensure_folder()

        image_bytes, extension = self.cataas_client.get_cat_image(text)

        image_filename = self._build_filename(text, extension)
        disk_image_path = f"{GROUP_FOLDER}/{image_filename}"

        self.yandex_disk_client.upload_bytes(disk_image_path, image_bytes)

        file_info = FileInfo(
            file_name=image_filename,
            text=text,
            size_bytes=len(image_bytes),
        )

        self._update_json(file_info)

        return image_filename, JSON_FILE_NAME
    
    def _ensure_folder(self) -> None:
      self.yandex_disk_client.create_folder(GROUP_FOLDER)
    
    def _build_filename(self, text: str, extension: str) -> str:
        safe_name = sanitize_filename(text)
        return f"{safe_name}.{extension}"


    def _update_json(self, file_info: FileInfo) -> None:
        disk_json_path = f"{GROUP_FOLDER}/{JSON_FILE_NAME}"

        existing_json_bytes = self.yandex_disk_client.download_bytes(disk_json_path)

        if existing_json_bytes is None:
            json_data = []
        else:
            json_data = bytes_to_json(existing_json_bytes)

        json_data.append(file_info.to_dict())

        updated_json_bytes = json_to_bytes(json_data)

        self.yandex_disk_client.upload_bytes(disk_json_path, updated_json_bytes)