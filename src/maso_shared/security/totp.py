from __future__ import annotations

import base64
import hashlib
import hmac
import time
from urllib.parse import quote


def _decode_secret(secret: str) -> bytes:
    normalized = secret.strip().replace(" ", "").upper()
    return base64.b32decode(normalized + "=" * (-len(normalized) % 8), casefold=True)


def _code(secret: str, counter: int, digits: int = 6) -> str:
    digest = hmac.new(_decode_secret(secret), counter.to_bytes(8, "big"), hashlib.sha1).digest()
    offset = digest[-1] & 0x0F
    number = int.from_bytes(digest[offset : offset + 4], "big") & 0x7FFFFFFF
    return f"{number % (10**digits):0{digits}d}"


def verify_totp(secret: str, code: str, *, now: float | None = None, window: int = 1) -> bool:
    """Verify an RFC 6238 6-digit code with a bounded clock-skew window."""

    normalized = "".join(code.split())
    if len(normalized) != 6 or not normalized.isdigit():
        return False
    counter = int((time.time() if now is None else now) // 30)
    return any(hmac.compare_digest(_code(secret, counter + delta), normalized) for delta in range(-window, window + 1))


def totp_provisioning_uri(secret: str, *, account: str, issuer: str) -> str:
    return (
        "otpauth://totp/"
        f"{quote(issuer)}:{quote(account)}?secret={quote(secret)}"
        f"&issuer={quote(issuer)}&algorithm=SHA1&digits=6&period=30"
    )
