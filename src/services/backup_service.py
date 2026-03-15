from config import GROUP_FOLDER, JSON_FILE_NAME
from src.clients.cataas_client import CataasClient
from src.clients.yandex_disk_client import YandexDiskClient
from src.models.file_info import FileInfo
from src.utils.file_utils import sanitize_filename
from src.utils.json_utils import save_json_file, read_json_file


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
        json_data = read_json_file(JSON_FILE_NAME)

        json_data.append(file_info.to_dict())

        save_json_file(JSON_FILE_NAME, json_data)

        with open(JSON_FILE_NAME, "rb") as json_file:
            self.yandex_disk_client.upload_bytes(
                f"{GROUP_FOLDER}/{JSON_FILE_NAME}",
                json_file.read(),
            )