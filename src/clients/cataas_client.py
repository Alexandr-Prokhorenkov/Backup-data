import requests
from urllib.parse import quote

from config import CATAAS_API, CATAAS_TIMEOUT


class CataasClient:
    def get_cat_image(self, text: str) -> tuple[bytes, str]:
        encoded_text = quote(text, safe="")
        url = f"{CATAAS_API}/cat/says/{encoded_text}"

        params = {
            "fontSize": 50,
            "fontColor": "white",
        }

        response = requests.get(url, params=params, timeout=CATAAS_TIMEOUT)
        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "").lower()

        print("URL:", response.url)
        print("STATUS:", response.status_code)
        print("CONTENT-TYPE:", content_type)
        print("SIZE:", len(response.content))

        if "image" not in content_type:
            raise Exception(
                f"Сервис вернул не изображение. "
                f"Content-Type: {content_type}. "
                f"Ответ: {response.text[:300]}"
            )

        if "gif" in content_type:
            extension = "gif"
        elif "png" in content_type:
            extension = "png"
        else:
            extension = "jpg"

        return response.content, extension