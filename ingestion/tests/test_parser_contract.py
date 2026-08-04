from pathlib import Path

from ingestion.runtime import bootstrap
from ingestion.parsers.base import BaseParser


def test_all_parsers_follow_contract():

    runtime = bootstrap()

    for item in runtime.parser.list_metadata():

        parser_cls = item.item

        assert issubclass(
            parser_cls,
            BaseParser,
        )

        parser = parser_cls()

        assert hasattr(
            parser,
            "supports",
        )

        assert hasattr(
            parser,
            "parse",
        )

        assert isinstance(
            parser.supported_extensions,
            list,
        )
