from __future__ import annotations

import hashlib


def sha256_digest(value: str) -> str:
    """Return a SHA-256 digest for an opaque security token."""

    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def sha512_digest(value: str) -> str:
    """Return a version-stable digest for an opaque token."""

    return hashlib.sha512(value.encode("utf-8")).hexdigest()
