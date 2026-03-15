from dataclasses import asdict, dataclass


@dataclass
class FileInfo:
    file_name: str
    text: str
    size_bytes: int

    def to_dict(self) -> dict:
        return asdict(self)