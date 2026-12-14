from __future__ import annotations

from enum import StrEnum


class MfaMethod(StrEnum):
    TOTP = "totp"
    BACKUP_CODE = "backup_code"


class MfaChallengePurpose(StrEnum):
    LOGIN = "login"
    ENROLLMENT = "enrollment"
    RE_ENROLLMENT = "re_enrollment"
