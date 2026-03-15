from config import DEFAULT_CAT_FILE_NAME


def sanitize_filename(name: str) -> str:
    invalid_chars = '<>:"/\\|?*'
    sanitized = "".join("_" if ch in invalid_chars else ch for ch in name).strip()
    return sanitized or DEFAULT_CAT_FILE_NAME