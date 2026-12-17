"""Framework-neutral MFA and secret-handling primitives.

This package deliberately contains no database, web-framework, tenant, or
application policy code. Applications provide persistence and policy through
their own adapters.
"""

from .auth import (
    AUTH_VERSION_CLAIM,
    DEFAULT_SESSION_POLICY,
    SESSION_EXPIRY_CLAIM,
    AuthClaimsError,
    SessionExpiredError,
    SessionPolicy,
    TokenKind,
    auth_version_from_claims,
    auth_version_matches,
    coerce_session_deadline,
    remaining_session_ttl,
    session_claims,
    session_deadline,
    session_deadline_from_claims,
    token_expiry,
    validate_auth_claims,
)
from .backup_codes import BackupCode, generate_backup_codes, normalize_backup_code
from .contracts import MfaChallengePurpose, MfaMethod
from .crypto import AesGcmSecretBox
from .digests import sha256_digest, sha512_digest
from .opaque_tokens import (
    opaque_token_digest,
    opaque_token_expires_at,
    opaque_token_is_valid,
    opaque_token_matches,
)
from .protocols import Clock, SecretBox, TokenDigester, TotpProvider
from .randomness import generate_opaque_token
from .totp import totp_provisioning_uri, verify_totp

__all__ = [
    "AUTH_VERSION_CLAIM",
    "DEFAULT_SESSION_POLICY",
    "SESSION_EXPIRY_CLAIM",
    "AesGcmSecretBox",
    "AuthClaimsError",
    "BackupCode",
    "Clock",
    "MfaChallengePurpose",
    "MfaMethod",
    "SecretBox",
    "SessionExpiredError",
    "SessionPolicy",
    "TokenDigester",
    "TokenKind",
    "TotpProvider",
    "auth_version_from_claims",
    "auth_version_matches",
    "coerce_session_deadline",
    "generate_backup_codes",
    "generate_opaque_token",
    "normalize_backup_code",
    "opaque_token_digest",
    "opaque_token_expires_at",
    "opaque_token_is_valid",
    "opaque_token_matches",
    "remaining_session_ttl",
    "session_claims",
    "session_deadline",
    "session_deadline_from_claims",
    "sha256_digest",
    "sha512_digest",
    "token_expiry",
    "totp_provisioning_uri",
    "validate_auth_claims",
    "verify_totp",
]
