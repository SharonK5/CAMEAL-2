from pathlib import Path

from ingestion.runtime import bootstrap


def test_parser_resolution_matrix():

    runtime = bootstrap()

    cases = {
        "report.pdf": "PDFParser",
        "data.csv": "CSVParser",
        "config.json": "JSONParser",
        "schema.yaml": "YAMLParser",
        "document.xml": "XMLParser",
        "slides.pptx": "PowerPointParser",
        "sheet.xlsx": "ExcelParser",
        "letter.docx": "WordParser",
        "backup.zip": "ArchiveParser",
        "notes.md": "MarkdownParser",
        "page.html": "HTMLParser",
    }

    failures = []

    for filename, expected in cases.items():

        parser = runtime.parser.resolve_for_file(
            Path(filename)
        )

        if parser.__name__ != expected:
            failures.append(
                f"{filename}: "
                f"{parser.__name__} != {expected}"
            )

    assert not failures, failures
