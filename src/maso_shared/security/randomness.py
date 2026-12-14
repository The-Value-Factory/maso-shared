from __future__ import annotations

import secrets


def generate_opaque_token() -> str:
    """Return a 256-bit URL-safe token suitable for pre-auth challenges."""

    return secrets.token_urlsafe(32)
