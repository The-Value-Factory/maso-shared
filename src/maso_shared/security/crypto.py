from __future__ import annotations

import base64
import json
import secrets
from dataclasses import dataclass


@dataclass(frozen=True)
class SecretEnvelope:
    algorithm: str
    key_version: str
    nonce: str
    ciphertext: str

    def serialize(self) -> str:
        return json.dumps(self.__dict__, separators=(",", ":"), sort_keys=True)

    @classmethod
    def parse(cls, value: str) -> SecretEnvelope:
        data = json.loads(value)
        return cls(
            algorithm=str(data["algorithm"]),
            key_version=str(data["key_version"]),
            nonce=str(data["nonce"]),
            ciphertext=str(data["ciphertext"]),
        )


class AesGcmSecretBox:
    """Versioned AES-256-GCM envelope used for TOTP seeds.

    The application owns key retrieval and rotation. The envelope contains no
    key material and is deliberately independent of a database or web stack.
    """

    algorithm = "aes-256-gcm.v1"

    def __init__(self, key: bytes, *, key_version: str) -> None:
        if len(key) != 32:
            raise ValueError("AES-256-GCM keys must be exactly 32 bytes")
        self._key = key
        self._key_version = key_version

    def encrypt(self, plaintext: str, *, associated_data: bytes = b"") -> str:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM

        nonce = secrets.token_bytes(12)
        ciphertext = AESGCM(self._key).encrypt(nonce, plaintext.encode(), associated_data)
        return SecretEnvelope(
            algorithm=self.algorithm,
            key_version=self._key_version,
            nonce=base64.urlsafe_b64encode(nonce).decode(),
            ciphertext=base64.urlsafe_b64encode(ciphertext).decode(),
        ).serialize()

    def decrypt(self, envelope: str, *, associated_data: bytes = b"") -> str:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM

        parsed = SecretEnvelope.parse(envelope)
        if parsed.algorithm != self.algorithm or parsed.key_version != self._key_version:
            raise ValueError("unsupported or stale secret envelope")
        plaintext = AESGCM(self._key).decrypt(
            base64.urlsafe_b64decode(parsed.nonce),
            base64.urlsafe_b64decode(parsed.ciphertext),
            associated_data,
        )
        return plaintext.decode()
