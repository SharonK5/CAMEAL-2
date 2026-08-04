"""
Extract compressed archives when required.
"""

import zipfile
import tarfile

from .base_stage import BaseStage


class DecompressionStage(BaseStage):

    name = "decompression"

    def execute(self, context):

        path = context.resource

        if zipfile.is_zipfile(path):

            context.metadata["archive"] = "zip"

        elif tarfile.is_tarfile(path):

            context.metadata["archive"] = "tar"

        return context
