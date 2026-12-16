"""Framework-neutral helpers for short-lived opaque security tokens.

Applications own persistence, transactions, delivery, and one-time-use
state. These helpers only handle token comparison and expiry decisions.
"""

from __future__ import annotations

import hmac
from datetime import datetime, timedelta, timezone

from .digests import sha256_digest


def opaque_token_digest(token: str) -> str:
    """Return the SHA-256 digest suitable for storing an opaque token."""

    if not isinstance(token, str) or not token:
        raise ValueError("token must be a non-empty string")
    return sha256_digest(token)


def opaque_token_matches(token: str, expected_digest: str) -> bool:
    """Compare a presented opaque token with its stored digest safely."""

    if not isinstance(token, str) or not token:
        return False
    if not isinstance(expected_digest, str) or not expected_digest:
        return False
    try:
        return hmac.compare_digest(opaque_token_digest(token), expected_digest)
    except (TypeError, ValueError):
        return False


def opaque_token_expires_at(
    ttl: timedelta,
    *,
    now: datetime | None = None,
) -> datetime:
    """Create an aware UTC expiry timestamp for an opaque token."""

    if ttl <= timedelta(0):
        raise ValueError("ttl must be positive")
    current = _as_utc(now or datetime.now(timezone.utc))
    return current + ttl


def opaque_token_is_valid(
    token: str,
    expected_digest: str,
    expires_at: datetime,
    *,
    now: datetime | None = None,
) -> bool:
    """Validate token digest and expiry, failing closed on bad input.

    One-time use remains an application/database concern and must be enforced
    atomically by the consuming application.
    """

    if not opaque_token_matches(token, expected_digest):
        return False
    try:
        current = _as_utc(now or datetime.now(timezone.utc))
        return _as_utc(expires_at) > current
    except (AttributeError, TypeError, ValueError, OverflowError):
        return False


def _as_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        raise ValueError("security timestamps must be timezone-aware")
    return value.astimezone(timezone.utc)
