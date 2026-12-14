import base64

from maso_shared.security import (
    AesGcmSecretBox,
    generate_backup_codes,
    normalize_backup_code,
    sha512_digest,
    totp_provisioning_uri,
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
