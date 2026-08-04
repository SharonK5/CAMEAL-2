"""
Image ingestion parser.

Handles:
- scanned documents
- photographs
- diagrams
"""

from PIL import Image

from .base import BaseParser


class ImageParser(BaseParser):

    supported_types = [

        "image/png",
        "image/jpeg",
        "image/tiff"

    ]


    def __init__(
        self,
        ocr_engine=None,
        vision_model=None,
    ):

        self.ocr_engine = ocr_engine

        self.vision_model = vision_model



    def can_parse(
        self,
        source_type: str,
    ):

        return (
            source_type
            in self.supported_types
        )



    def parse(
        self,
        source,
    ):


        image = Image.open(
            source
        )


        text = ""


        if self.ocr_engine:

            text = (
                self.ocr_engine.extract(
                    image
                )
            )



        description = None


        if self.vision_model:

            description = (
                self.vision_model.describe(
                    image
                )
            )



        return {

            "content": text,

            "metadata": {

                "width":
                    image.width,

                "height":
                    image.height,

                "vision_description":
                    description

            },

            "content_type":
                "image",

            "extraction_method":
                "image_parser"
        }
