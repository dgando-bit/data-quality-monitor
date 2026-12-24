from pathlib import Path
from uuid import UUID


class DatasetStorage:
    def __init__(self, root: Path) -> None:
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def save(self, dataset_id: UUID, content: bytes) -> Path:
        file_path = self.root / f"{dataset_id}.csv"
        file_path.write_bytes(content)
        return file_path

    def delete(self, dataset_id: UUID) -> None:
        file_path = self.root / f"{dataset_id}.csv"
        file_path.unlink(missing_ok=True)