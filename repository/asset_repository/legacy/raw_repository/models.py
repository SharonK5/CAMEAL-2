# repository/data_memory/raw_repository/models.py
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, Dict, Any
from enum import Enum

from ...foundation.models import BaseEntity


class SourceType(str, Enum):
    """Type of source for raw data."""
    DOCUMENT = "document"
    DATASET = "dataset"
    GEOSPATIAL = "geospatial"
    SENSOR = "sensor"
    SURVEY = "survey"
    MULTIMEDIA = "multimedia"
    EXTERNAL = "external"
    MACHINE = "machine"
    USER = "user"
    ARCHIVE = "archive"


class FileFormat(str, Enum):
    """File format of raw data."""
    PDF = "pdf"
    DOCX = "docx"
    XLSX = "xlsx"
    CSV = "csv"
    PPT = "ppt"
    TXT = "txt"
    MD = "md"
    HTML = "html"
    JSON = "json"
    XML = "xml"
    YAML = "yaml"
    SHAPEFILE = "shp"
    GEOJSON = "geojson"
    RASTER = "raster"
    JPG = "jpg"
    PNG = "png"
    MP4 = "mp4"
    MP3 = "mp3"
    OTHER = "other"


@dataclass
class RawDocument(BaseEntity):
    """Raw document with content reference and metadata."""
    source_type: SourceType
    file_format: FileFormat
    filename: str
    storage_path: str
    content_hash: Optional[str] = None
    ingested_at: datetime = field(default_factory=datetime.now)
    size_bytes: Optional[int] = None


@dataclass
class RawDataset(BaseEntity):
    """Raw dataset with schema and row count."""
    source_type: SourceType
    format: FileFormat
    name: str
    storage_path: str
    schema: Optional[Dict[str, Any]] = None
    row_count: Optional[int] = None
    ingested_at: datetime = field(default_factory=datetime.now)
    size_bytes: Optional[int] = None
