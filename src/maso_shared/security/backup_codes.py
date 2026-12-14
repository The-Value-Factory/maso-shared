from __future__ import annotations

import secrets
from dataclasses import dataclass


@dataclass(frozen=True)
class BackupCode:
    """A code that may be displayed once and hashed by the consuming app."""

    value: str


def normalize_backup_code(value: str) -> str:
    return "".join(value.split()).replace("-", "").upper()


def generate_backup_codes(count: int = 10) -> list[BackupCode]:
    if count < 1:
        raise ValueError("count must be positive")
    return [BackupCode(f"{secrets.randbelow(10**10):010d}") for _ in range(count)]
