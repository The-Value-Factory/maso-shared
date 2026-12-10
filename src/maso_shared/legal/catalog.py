"""Read the versioned legal-document catalog shipped with maso-shared."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


def _legal_root() -> Path:
    """Return the legal source directory in an editable checkout or wheel."""
    package_root = Path(__file__).resolve().parent
    packaged = package_root / "manifest.json"
    if packaged.exists():
        return package_root
    return package_root.parents[2] / "legal"


@dataclass(frozen=True)
class LegalDocument:
    id: str
    title: str
    version: str
    effective_date: str
    source: str
    consumers: tuple[str, ...]


class LegalCatalog:
    def __init__(self, root: Path, payload: dict[str, Any]) -> None:
        self.root = root
        self.payload = payload
        self.documents = tuple(
            LegalDocument(
                id=item["id"],
                title=item["title"],
                version=item["version"],
                effective_date=item["effective_date"],
                source=item["source"],
                consumers=tuple(item.get("consumers", [])),
            )
            for item in payload.get("documents", [])
        )

    def document(self, document_id: str) -> LegalDocument:
        for document in self.documents:
            if document.id == document_id:
                return document
        raise KeyError(document_id)

    def source_path(self, source: str) -> Path:
        path = (self.root / source).resolve()
        if self.root.resolve() not in path.parents:
            raise ValueError(f"legal source escapes catalog root: {source}")
        return path

    def read_source(self, source: str) -> str:
        return self.source_path(source).read_text(encoding="utf-8")


def load_catalog(root: Path | None = None) -> LegalCatalog:
    legal_root = (root or _legal_root()).resolve()
    manifest = legal_root / "manifest.json"
    payload = json.loads(manifest.read_text(encoding="utf-8"))
    return LegalCatalog(legal_root, payload)
