from __future__ import annotations

from pathlib import Path
from urllib.parse import urlparse
from typing import Optional, List, Dict, Any

from core.registry import (
    BaseRegistry,
    RegistryInfo,
    RegistryCategory,
)


class ParserRegistry(BaseRegistry[type]):
    """
    Canonical parser registry.

    Resolves parsers by MIME type or by file extension.
    """

    def __init__(
        self,
        info: RegistryInfo | None = None,
    ):

        if info is None:

            info = RegistryInfo(
                name="parser",
                category=RegistryCategory.INFRASTRUCTURE,
                version="2.0",
                owner="ingestion",
                description="Document parser registry",
            )

        super().__init__(info)
        
        # MIME type to parser name mapping
        self._mime_mapping: Dict[str, str] = {}

    def register(
        self,
        name: str,
        parser_class: type,
        replace: bool = False,
        mime_types: Optional[List[str]] = None,
    ) -> None:
        """
        Register a parser with optional MIME type mappings.
        """
        # If replace is True and item exists, remove it first
        if replace and self.exists(name):
            self.remove(name)
        
        # Register using BaseRegistry.register
        super().register(name, parser_class)
        
        # Register MIME type mappings if provided
        if mime_types:
            for mime in mime_types:
                self._mime_mapping[mime.lower()] = name

    def resolve(
        self,
        mime_type: str,
    ) -> type:
        """
        Resolve parser by MIME type.
        """
        mime_type = mime_type.lower()
        
        # Check if we have a direct mapping
        parser_name = self._mime_mapping.get(mime_type)
        
        if parser_name is None:
            # Fallback to extension-based mapping
            extension_map = {
                "text/plain": "text",
                "application/pdf": "pdf",
                "text/csv": "csv",
                "application/json": "json",
                "application/xml": "xml",
                "text/xml": "xml",
                "text/html": "html",
                "text/markdown": "markdown",
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document": "word",
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": "excel",
                "application/vnd.openxmlformats-officedocument.presentationml.presentation": "powerpoint",
            }
            parser_name = extension_map.get(mime_type)
        
        if parser_name is None:
            raise KeyError(
                f"No parser registered for MIME type: {mime_type}"
            )
        
        # Use BaseRegistry.resolve
        return super().resolve(parser_name)

    def resolve_for_uri(
        self,
        source_uri: str,
    ) -> type:
        """
        Resolve parser from a document source URI.
        """
        parsed = urlparse(source_uri)
        path = Path(parsed.path)
        return self.resolve_for_path(path)

    def resolve_for_path(
        self,
        path: Path,
    ) -> type:
        """
        Resolve parser by file path.
        """
        for item in self.list_metadata():
            parser_class = item.item
            parser = parser_class()
            if hasattr(parser, 'supports') and parser.supports(path):
                return parser_class

        raise ValueError(
            f"No parser supports {path}"
        )

    def get_parser_for_mime(
        self,
        mime: str,
    ) -> type:
        """
        Backward compatibility method.
        """
        return self.resolve(mime)

    def list_parsers(self) -> List[str]:
        """
        List all registered parser names.
        """
        return [item.item.__name__ for item in self.list_metadata()]

    def unregister_parser(
        self,
        name: str,
    ) -> None:
        """
        Unregister a parser.
        """
        self.remove(name)
        
        # Remove from MIME mapping
        for mime, parser_name in list(self._mime_mapping.items()):
            if parser_name == name:
                del self._mime_mapping[mime]
