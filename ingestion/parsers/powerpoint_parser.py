"""
PowerPoint parser.
"""

from pathlib import Path

from pptx import Presentation

from .base import BaseParser



class PowerPointParser(BaseParser):

    supported_extensions = [
        ".pptx"
    ]


    def parse(
        self,
        file_path: Path
    ) -> dict:


        presentation = Presentation(
            file_path
        )


        slides = []


        for number, slide in enumerate(
            presentation.slides
        ):

            elements = []


            for shape in slide.shapes:

                if hasattr(
                    shape,
                    "text"
                ):

                    text = (
                        shape.text
                        .strip()
                    )

                    if text:

                        elements.append(
                            text
                        )


            slides.append(
                {
                    "slide": number + 1,
                    "content": elements
                }
            )


        return {

            "type": "powerpoint",

            "source": str(file_path),

            "slides": slides,

            "slide_count": len(slides)

        }
