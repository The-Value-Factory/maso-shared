from __future__ import annotations

import hashlib


def sha512_digest(value: str) -> str:
    """Return a version-stable digest for an opaque token."""

    return hashlib.sha512(value.encode("utf-8")).hexdigest()
