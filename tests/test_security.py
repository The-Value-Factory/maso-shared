import base64
from datetime import datetime, timedelta, timezone

import pytest

from maso_shared.security import (
    AesGcmSecretBox,
    AuthClaimsError,
    SessionExpiredError,
    TokenKind,
    auth_version_from_claims,
    auth_version_matches,
    generate_backup_codes,
    normalize_backup_code,
    opaque_token_digest,
    opaque_token_expires_at,
    opaque_token_is_valid,
    opaque_token_matches,
    remaining_session_ttl,
    session_claims,
    session_deadline,
    session_deadline_from_claims,
    sha512_digest,
    token_expiry,
    totp_provisioning_uri,
    validate_auth_claims,
    verify_totp,
)


def test_backup_codes_are_unique_and_normalized() -> None:
    codes = generate_backup_codes()
    assert len(codes) == 10
    assert len({code.value for code in codes}) == 10
    assert normalize_backup_code("12-34 56 7890") == "1234567890"


def test_totp_and_provisioning_uri() -> None:
    secret = base64.b32encode(b"12345678901234567890").decode().rstrip("=")
    assert verify_totp(secret, "287082", now=59, window=0)
    assert "otpauth://totp/" in totp_provisioning_uri(secret, account="a@example.com", issuer="Maso")


def test_aes_gcm_envelope_is_versioned() -> None:
    box = AesGcmSecretBox(b"k" * 32, key_version="v1")
    encrypted = box.encrypt("seed", associated_data=b"user:1")
    assert box.decrypt(encrypted, associated_data=b"user:1") == "seed"


def test_opaque_token_digest_is_stable() -> None:
    assert sha512_digest("token") == sha512_digest("token")
    assert sha512_digest("token") != sha512_digest("other")


def test_auth_policy_uses_fixed_absolute_session_deadline() -> None:
    now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    deadline = session_deadline(now)

    assert deadline == now + timedelta(days=14)
    assert token_expiry(TokenKind.ACCESS, deadline, now=now) == now + timedelta(minutes=15)
    assert token_expiry(TokenKind.REFRESH, deadline, now=now) == deadline


def test_auth_policy_shrinks_access_and_refresh_expiry_near_deadline() -> None:
    now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    deadline = now + timedelta(minutes=5)

    assert token_expiry(TokenKind.ACCESS, deadline, now=now) == deadline
    assert token_expiry(TokenKind.REFRESH, deadline, now=now) == deadline
    assert remaining_session_ttl(deadline, now=now) == timedelta(minutes=5)


def test_auth_claims_and_version_matching_fail_closed() -> None:
    now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    deadline = session_deadline(now)
    claims = session_claims(3, deadline)

    assert session_deadline_from_claims(claims) == deadline
    assert auth_version_matches("3", 3)
    assert not auth_version_matches("bad", 3)

    with pytest.raises(SessionExpiredError):
        session_deadline_from_claims({})


def test_expired_session_is_rejected() -> None:
    now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    with pytest.raises(SessionExpiredError):
        remaining_session_ttl(now - timedelta(seconds=1), now=now)


def test_auth_claim_validation_is_opt_in_and_fails_closed() -> None:
    now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    claims = session_claims(3, session_deadline(now))

    assert auth_version_from_claims(claims) == 3
    assert validate_auth_claims(claims, current_version=3, now=now) == session_deadline(now)

    with pytest.raises(AuthClaimsError):
        validate_auth_claims(claims, current_version=4, now=now)
    with pytest.raises(AuthClaimsError):
        auth_version_from_claims({})
    with pytest.raises(AuthClaimsError):
        auth_version_from_claims({"auth_version": 3.5})


def test_opaque_token_helpers_compare_and_expire_without_persistence() -> None:
    now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    token = "opaque-token"
    digest = opaque_token_digest(token)
    expires_at = opaque_token_expires_at(timedelta(hours=1), now=now)

    assert len(digest) == 64
    assert opaque_token_matches(token, digest)
    assert not opaque_token_matches("other", digest)
    assert opaque_token_is_valid(token, digest, expires_at, now=now)
    assert not opaque_token_is_valid(token, digest, expires_at, now=expires_at)
    assert not opaque_token_is_valid(token, digest, "not-a-date", now=now)  # type: ignore[arg-type]
