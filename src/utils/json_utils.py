import json


def json_to_bytes(data: list[dict]) -> bytes:
    return json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")


def bytes_to_json(data: bytes) -> list[dict]:
    if not data:
        return []

    return json.loads(data.decode("utf-8"))