"""
Collection of chunks.
"""

from dataclasses import dataclass, field

from .chunk import Chunk


@dataclass(slots=True)
class ChunkSet:

    strategy: str = "semantic"

    chunks: list[Chunk] = field(
        default_factory=list
    )

    def __iter__(self):

        return iter(self.chunks)

    def __len__(self):

        return len(self.chunks)

    def append(
        self,
        chunk: Chunk,
    ):

        self.chunks.append(chunk)
