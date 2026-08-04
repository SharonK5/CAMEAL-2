"""
Document statistics.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class DocumentStatistics:

    page_count: int = 0

    word_count: int = 0

    character_count: int = 0

    estimated_tokens: int = 0

    paragraph_count: int = 0

    table_count: int = 0

    figure_count: int = 0

    image_count: int = 0
