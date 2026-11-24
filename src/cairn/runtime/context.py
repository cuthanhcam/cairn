"""Restricted artifact IO surface for trusted task implementations."""

from collections.abc import Mapping
from types import MappingProxyType
from typing import Protocol

from cairn.domain.artifacts import ArtifactRef, StagedArtifact, StorageError


class TaskArtifactStore(Protocol):
    """Worker IO contract excludes publication and metadata writes."""

    def read(self, reference: ArtifactRef) -> bytes: ...

    def stage(
        self, attempt_id: str, data: bytes, media_type: str = "application/octet-stream"
    ) -> StagedArtifact: ...


class TaskContext:
    """Read declared artifact inputs and stage named outputs, without publishing."""

    def __init__(
        self,
        attempt_id: str,
        inputs: Mapping[str, ArtifactRef],
        output_names: tuple[str, ...],
        store: TaskArtifactStore,
    ) -> None:
        if len(set(output_names)) != len(output_names) or not output_names:
            raise StorageError("Output names must be nonempty and unique")
        self.attempt_id = attempt_id
        self._inputs = dict(inputs)
        self._output_names = output_names
        self._store = store
        self._outputs: dict[str, StagedArtifact] = {}

    def read_input(self, name: str) -> bytes:
        if name not in self._inputs:
            raise StorageError(f"Undeclared artifact input: {name}")
        return self._store.read(self._inputs[name])

    def write_output(
        self, name: str, data: bytes, media_type: str = "application/octet-stream"
    ) -> None:
        if name not in self._output_names or name in self._outputs:
            raise StorageError(f"Undeclared or already written output: {name}")
        self._outputs[name] = self._store.stage(self.attempt_id, data, media_type)

    @property
    def outputs(self) -> Mapping[str, StagedArtifact]:
        return MappingProxyType(self._outputs.copy())
