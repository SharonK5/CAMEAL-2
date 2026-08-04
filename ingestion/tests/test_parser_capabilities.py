from pathlib import Path

from ingestion.runtime import bootstrap


def test_all_registered_parsers_have_capabilities():

    runtime = bootstrap()

    failures = []

    for item in runtime.parser.list_metadata():

        parser_class = item.item
        parser = parser_class()

        extensions = getattr(
            parser,
            "supported_extensions",
            []
        )

        formats = getattr(
            parser,
            "supported_formats",
            []
        )

        if not extensions and not formats:
            failures.append(
                parser_class.__name__
            )

    assert not failures, (
        "Parsers missing capability declarations: "
        + ", ".join(failures)
    )
