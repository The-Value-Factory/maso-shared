from __future__ import annotations

from collections.abc import Callable
from typing import Protocol


class SecretBox(Protocol):
    def encrypt(self, plaintext: str, *, associated_data: bytes = b"") -> str: ...

    def decrypt(self, envelope: str, *, associated_data: bytes = b"") -> str: ...


class TokenDigester(Protocol):
    def __call__(self, value: str) -> str: ...


class TotpProvider(Protocol):
    def __call__(self, secret: str, code: str, *, now: float | None = None) -> bool: ...


Clock = Callable[[], float]
