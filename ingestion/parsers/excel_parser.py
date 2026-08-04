"""
Excel parser.
"""

from pathlib import Path

import pandas as pd

from .base import BaseParser



class ExcelParser(BaseParser):

    supported_extensions = [
        ".xlsx",
        ".xls"
    ]


    def parse(
        self,
        file_path: Path
    ) -> dict:


        workbook = pd.ExcelFile(
            file_path
        )


        sheets = {}


        for sheet in workbook.sheet_names:

            dataframe = pd.read_excel(
                file_path,
                sheet_name=sheet
            )


            sheets[sheet] = (
                dataframe
                .fillna("")
                .to_dict(
                    orient="records"
                )
            )


        return {

            "type": "excel",

            "source": str(file_path),

            "sheets": sheets,

            "sheet_count": len(sheets)

        }
