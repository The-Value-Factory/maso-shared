"""Framework-neutral authentication session policy.

JWT libraries and application-specific claims stay in the consuming
application. This module only defines the shared lifetime and invalidation
contract so applications cannot silently drift apart.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from enum import Enum
from typing import Any

AUTH_VERSION_CLAIM = "auth_version"
SESSION_EXPIRY_CLAIM = "session_expires_at"


class TokenKind(Enum):
    ACCESS = "access"
    REFRESH = "refresh"


class SessionExpiredError(ValueError):
    """Raised when a session deadline has passed or is missing."""


class AuthClaimsError(ValueError):
    """Raised when shared authentication claims are malformed or stale."""


@dataclass(frozen=True)
class SessionPolicy:
    """Common authentication lifetime policy for a consuming application."""

    access_ttl: timedelta = timedelta(minutes=15)
    session_ttl: timedelta = timedelta(days=14)

    def __post_init__(self) -> None:
        if self.access_ttl <= timedelta(0):
            raise ValueError("access_ttl must be positive")
        if self.session_ttl <= timedelta(0):
            raise ValueError("session_ttl must be positive")


DEFAULT_SESSION_POLICY = SessionPolicy()


def utc_now() -> datetime:
    """Return an aware UTC timestamp compatible with Python 3.9+."""

    return datetime.now(timezone.utc)


def session_deadline(
    now: datetime | None = None,
    *,
    policy: SessionPolicy = DEFAULT_SESSION_POLICY,
) -> datetime:
    """Create the fixed absolute deadline for a newly authenticated session."""

    current = _as_utc(now or utc_now())
    return current + policy.session_ttl


def coerce_session_deadline(value: float | datetime) -> datetime:
    """Normalize a JWT claim or datetime into an aware UTC deadline."""

    if isinstance(value, datetime):
        if value.tzinfo is None:
            raise ValueError("session deadline must be timezone-aware")
        return value.astimezone(timezone.utc)
    return datetime.fromtimestamp(float(value), tz=timezone.utc)


def session_deadline_from_claims(claims: dict[str, Any]) -> datetime:
    """Read the required absolute session deadline from verified claims."""

    value = claims.get(SESSION_EXPIRY_CLAIM)
    if value is None:
        raise SessionExpiredError("Token has no absolute session expiry")
    try:
        return coerce_session_deadline(value)
    except (TypeError, ValueError, OverflowError) as exc:
        raise SessionExpiredError("Token has an invalid absolute session expiry") from exc


def auth_version_from_claims(claims: dict[str, Any]) -> int:
    """Read and validate the credential-generation version from claims."""

    value = claims.get(AUTH_VERSION_CLAIM)
    if isinstance(value, bool) or value is None:
        raise AuthClaimsError("Token has no valid authentication version")
    if isinstance(value, int):
        version = value
    elif isinstance(value, str) and value.isdecimal():
        version = int(value)
    else:
        raise AuthClaimsError("Token has no valid authentication version")
    if version < 0:
        raise AuthClaimsError("Token has no valid authentication version")
    return version


def validate_auth_claims(
    claims: dict[str, Any],
    *,
    current_version: int | None = None,
    now: datetime | None = None,
) -> datetime:
    """Validate shared claims without knowing a JWT library or user model.

    Applications can use this opt-in helper after their own token signature
    verification and user lookup. It never performs I/O and fails closed for
    malformed, expired, or stale claims.
    """

    deadline = session_deadline_from_claims(claims)
    remaining_session_ttl(deadline, now=now)
    token_version = auth_version_from_claims(claims)
    if current_version is not None and not auth_version_matches(token_version, current_version):
        raise AuthClaimsError("Authentication version is no longer current")
    return deadline


def remaining_session_ttl(
    deadline: float | datetime,
    *,
    now: datetime | None = None,
) -> timedelta:
    """Return time remaining until a session deadline, failing closed when expired."""

    current = _as_utc(now or utc_now())
    remaining = coerce_session_deadline(deadline).timestamp() - current.timestamp()
    if remaining <= 0:
        raise SessionExpiredError("Authentication session has expired")
    return timedelta(seconds=remaining)


def token_expiry(
    kind: TokenKind,
    deadline: float | datetime,
    *,
    now: datetime | None = None,
    policy: SessionPolicy = DEFAULT_SESSION_POLICY,
) -> datetime:
    """Calculate an application JWT's expiry without extending its session."""

    current = _as_utc(now or utc_now())
    absolute_deadline = coerce_session_deadline(deadline)
    remaining = remaining_session_ttl(absolute_deadline, now=current)
    if kind is TokenKind.REFRESH:
        return absolute_deadline
    return current + min(policy.access_ttl, remaining)


def session_claims(auth_version: int, deadline: float | datetime) -> dict[str, int]:
    """Build the shared claims that every application token must carry."""

    absolute_deadline = coerce_session_deadline(deadline)
    return {
        AUTH_VERSION_CLAIM: int(auth_version),
        SESSION_EXPIRY_CLAIM: int(absolute_deadline.timestamp()),
    }


def auth_version_matches(token_version: int, current_version: int) -> bool:
    """Compare credential-generation versions using one shared rule."""

    try:
        return int(token_version) == int(current_version)
    except (TypeError, ValueError):
        return False


def _as_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        raise ValueError("authentication timestamps must be timezone-aware")
    return value.astimezone(timezone.utc)
