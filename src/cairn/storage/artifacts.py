"""Stage and publish immutable artifacts on one local filesystem."""

import hashlib
import os
from pathlib import Path
from uuid import UUID, uuid4

from cairn.domain.artifacts import ArtifactRef, StagedArtifact, StorageError


def _uuid(value: str) -> str:
    try:
        if str(UUID(value)) != value:
            raise ValueError("noncanonical UUID")
    except ValueError as error:
        raise StorageError("Expected canonical UUID for staging identity") from error
    return value


class FileArtifactStore:
    """Local trusted-code store; published content is verified on every read."""

    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.content = self.root / "artifacts" / "sha256"
        self.staging = self.root / "staging"
        self.content.mkdir(parents=True, exist_ok=True)
        self.staging.mkdir(parents=True, exist_ok=True)

    def _path(self, directory: Path, name: str) -> Path:
        path = directory / name
        if not path.resolve().is_relative_to(self.root):
            raise StorageError("Artifact path escapes the store")
        return path

    def stage(
        self, attempt_id: str, data: bytes, media_type: str = "application/octet-stream"
    ) -> StagedArtifact:
        directory = self._path(self.staging, _uuid(attempt_id))
        directory.mkdir(exist_ok=True)
        reference = ArtifactRef(hashlib.sha256(data).hexdigest(), len(data), media_type)
        token = str(uuid4())
        self._path(directory, token).write_bytes(data)
        return StagedArtifact(attempt_id, token, reference)

    def _read_verified(self, path: Path, reference: ArtifactRef) -> bytes:
        try:
            data = path.read_bytes()
        except OSError as error:
            raise StorageError(f"Artifact unavailable: {reference.digest}") from error
        if len(data) != reference.size or hashlib.sha256(data).hexdigest() != reference.digest:
            raise StorageError(f"Artifact integrity mismatch: {reference.digest}")
        return data

    def publish(self, staged: StagedArtifact) -> ArtifactRef:
        """Atomically create content without replacing an existing published file."""
        directory = self._path(self.staging, _uuid(staged.attempt_id))
        source = self._path(directory, _uuid(staged.token))
        self._read_verified(source, staged.reference)
        destination = self._path(self.content, staged.reference.digest)
        try:
            os.link(source, destination)
        except FileExistsError:
            self._read_verified(destination, staged.reference)
        source.unlink()
        return staged.reference

    def read(self, reference: ArtifactRef) -> bytes:
        return self._read_verified(self._path(self.content, reference.digest), reference)

    def verify(self, reference: ArtifactRef) -> None:
        self.read(reference)
