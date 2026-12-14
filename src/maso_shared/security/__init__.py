"""Framework-neutral MFA and secret-handling primitives.

This package deliberately contains no database, web-framework, tenant, or
application policy code. Applications provide persistence and policy through
their own adapters.
"""

from .backup_codes import BackupCode, generate_backup_codes, normalize_backup_code
from .contracts import MfaChallengePurpose, MfaMethod
from .crypto import AesGcmSecretBox
from .digests import sha512_digest
from .protocols import Clock, SecretBox, TokenDigester, TotpProvider
from .randomness import generate_opaque_token
from .totp import totp_provisioning_uri, verify_totp

__all__ = [
    "AesGcmSecretBox",
    "BackupCode",
    "Clock",
    "MfaChallengePurpose",
    "MfaMethod",
    "SecretBox",
    "TokenDigester",
    "TotpProvider",
    "generate_backup_codes",
    "generate_opaque_token",
    "normalize_backup_code",
    "sha512_digest",
    "totp_provisioning_uri",
    "verify_totp",
]
