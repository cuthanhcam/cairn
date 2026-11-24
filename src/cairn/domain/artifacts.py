"""Content-addressed output contracts independent of storage implementations."""

import re
from dataclasses import dataclass


class StorageError(RuntimeError):
    """Storage integrity or lifecycle contract was violated."""


@dataclass(frozen=True)
class ArtifactRef:
    """Immutable byte identity with explicit interpretation metadata."""

    digest: str
    size: int
    media_type: str = "application/octet-stream"
    schema_version: int = 1

    def __post_init__(self) -> None:
        if not isinstance(self.digest, str) or not re.fullmatch(r"[0-9a-f]{64}", self.digest):
            raise StorageError("Expected lowercase SHA-256 digest")
        if type(self.size) is not int or self.size < 0:
            raise StorageError("Artifact size must be a nonnegative integer")
        if not isinstance(self.media_type, str) or not self.media_type.strip():
            raise StorageError("Artifact interpretation metadata is invalid")
        if type(self.schema_version) is not int or self.schema_version != 1:
            raise StorageError("Unsupported artifact schema version")


@dataclass(frozen=True)
class StagedArtifact:
    """Store-owned staging token; never a user-selected filesystem path."""

    attempt_id: str
    token: str
    reference: ArtifactRef
