"""
Audio parser.

Converts audio into textual evidence.
"""

from .base import BaseParser


class AudioParser(BaseParser):

    supported_types = [

        "audio/wav",
        "audio/mp3",
        "audio/mpeg"

    ]


    def __init__(
        self,
        speech_engine=None,
    ):

        self.speech_engine = speech_engine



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


        transcript = ""


        if self.speech_engine:

            transcript = (
                self.speech_engine.transcribe(
                    source
                )
            )


        return {

            "content":
                transcript,

            "metadata": {

                "modality":
                    "audio"

            },

            "content_type":
                "audio",

            "extraction_method":
                "audio_parser"
        }
