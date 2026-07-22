"""
Entry point. Run this file. All settings live in config.py.
"""

import pandas as pd

from config import Config
from page_layouts import get_layout
from row_resolver import RowResolver
from pdf_extractor import PdfGroupExtractor


def main():
    config = Config()

    ra_excel = pd.read_excel(config.ra_excel_path)

    row_resolver = RowResolver(
        dataframe=ra_excel,
        name_col=config.name_col,
        meter_col=config.meter_col,
        group_col=config.group_col,
        start_row=config.start_row,
        end_row=config.end_row,
    )

    layout = get_layout(config.pdf_structure)

    extractor = PdfGroupExtractor(config, row_resolver, layout)
    extractor.run()


if __name__ == "__main__":
    main()