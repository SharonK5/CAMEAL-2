from importlib import import_module


PARSER_IMPORTS = {
    "pdf": {
        "module": "ingestion.parsers.pdf_parser",
        "class": "PDFParser",
        "required": True,
        "mime_types": ["application/pdf"],
    },

    "csv": {
        "module": "ingestion.parsers.csv_parser",
        "class": "CSVParser",
        "required": True,
        "mime_types": ["text/csv"],
    },

    "json": {
        "module": "ingestion.parsers.json_parser",
        "class": "JSONParser",
        "required": True,
        "mime_types": ["application/json"],
    },

    "yaml": {
        "module": "ingestion.parsers.yaml_parser",
        "class": "YAMLParser",
        "required": True,
        "mime_types": ["application/yaml", "text/yaml"],
    },

    "xml": {
        "module": "ingestion.parsers.xml_parser",
        "class": "XMLParser",
        "required": True,
        "mime_types": ["application/xml", "text/xml"],
    },

    "word": {
        "module": "ingestion.parsers.word_parser",
        "class": "WordParser",
        "required": True,
        "mime_types": [
            "application/msword",
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        ],
    },

    "excel": {
        "module": "ingestion.parsers.excel_parser",
        "class": "ExcelParser",
        "required": True,
        "mime_types": [
            "application/vnd.ms-excel",
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        ],
    },

    "powerpoint": {
        "module": "ingestion.parsers.powerpoint_parser",
        "class": "PowerPointParser",
        "required": True,
        "mime_types": [
            "application/vnd.ms-powerpoint",
            "application/vnd.openxmlformats-officedocument.presentationml.presentation",
        ],
    },

    "archive": {
        "module": "ingestion.parsers.archive_parser",
        "class": "ArchiveParser",
        "required": True,
        "mime_types": [
            "application/zip",
            "application/x-tar",
            "application/gzip",
        ],
    },

    "video": {
        "module": "ingestion.parsers.video_parser",
        "class": "VideoParser",
        "required": False,
        "mime_types": ["video/mp4", "video/mpeg", "video/quicktime"],
    },

    "markdown": {
        "module": "ingestion.parsers.markdown_parser",
        "class": "MarkdownParser",
        "required": False,
        "mime_types": ["text/markdown"],
    },

    "html": {
        "module": "ingestion.parsers.html_parser",
        "class": "HTMLParser",
        "required": False,
        "mime_types": ["text/html"],
    },

    "text": {
        "module": "ingestion.parsers.text_parser",
        "class": "TextParser",
        "required": True,
        "mime_types": ["text/plain"],
    },
}


def register_parsers(parser_registry):
    """
    Register all parsers with the registry.
    """
    for name, config in PARSER_IMPORTS.items():

        module_name = config["module"]
        class_name = config["class"]
        required = config["required"]
        mime_types = config.get("mime_types", [])

        try:

            module = import_module(
                module_name
            )

            parser_class = getattr(
                module,
                class_name,
            )

            parser_registry.register(
                name,
                parser_class,
                replace=True,
                mime_types=mime_types,
            )


        except ModuleNotFoundError as exc:

            if required:
                raise RuntimeError(
                    f"Required parser '{name}' unavailable: {exc}"
                ) from exc

            print(
                f"Skipping optional parser '{name}': {exc}"
            )


        except Exception as exc:

            raise RuntimeError(
                f"Failed loading parser '{name}': {exc}"
            ) from exc
