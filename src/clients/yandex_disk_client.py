import requests

from config import UPLOAD_TIMEOUT, YANDEX_DISK_API, YANDEX_TIMEOUT


class YandexDiskClient:
    def __init__(self, token: str) -> None:
        self.token = token

    def _get_headers(self) -> dict:
        return {
            "Authorization": f"OAuth {self.token}"
        }

    def create_folder(self, folder_name: str) -> None:
        params = {
            "path": folder_name
        }

        response = requests.put(
            YANDEX_DISK_API,
            headers=self._get_headers(),
            params=params,
            timeout=YANDEX_TIMEOUT,
        )

        if response.status_code not in (201, 409):
            raise Exception(
                f"Не удалось создать папку '{folder_name}'. "
                f"Код: {response.status_code}, ответ: {response.text}"
            )

    def get_upload_url(self, disk_path: str) -> str:
        params = {
            "path": disk_path,
            "overwrite": "true",
        }

        response = requests.get(
            f"{YANDEX_DISK_API}/upload",
            headers=self._get_headers(),
            params=params,
            timeout=YANDEX_TIMEOUT,
        )
        response.raise_for_status()

        href = response.json().get("href")
        if not href:
            raise Exception("Яндекс.Диск не вернул ссылку для загрузки файла.")

        return href

    def upload_bytes(self, disk_path: str, data: bytes) -> None:
        upload_url = self.get_upload_url(disk_path)
        response = requests.put(upload_url, data=data, timeout=UPLOAD_TIMEOUT)

        if response.status_code not in (201, 202):
            raise Exception(
                f"Не удалось загрузить файл '{disk_path}'. "
                f"Код: {response.status_code}, ответ: {response.text}"
            )
        
    def get_download_url(self, disk_path: str) -> str | None:
        params = {
            "path": disk_path,
        }

        response = requests.get(
            f"{YANDEX_DISK_API}/download",
            headers=self._get_headers(),
            params=params,
            timeout=YANDEX_TIMEOUT,
        )

        if response.status_code == 404:
            return None

        response.raise_for_status()

        return response.json().get("href")
    
    def download_bytes(self, disk_path: str) -> bytes | None:
        download_url = self.get_download_url(disk_path)

        if not download_url:
            return None

        response = requests.get(download_url, timeout=UPLOAD_TIMEOUT)
        response.raise_for_status()
        return response.content

  