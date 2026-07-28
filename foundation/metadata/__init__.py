"""
Foundation — Metadata Management.
"""
from knowledge.foundation.metadata.model import MetadataModel, FieldDefinition
from knowledge.foundation.metadata.registry import MetadataRegistry
from knowledge.foundation.metadata.metadata_registry import Metadata, Classification

__all__ = [
    "MetadataModel",
    "FieldDefinition",
    "MetadataRegistry",
    "Metadata",
    "Classification",
]
