"""
All the settings you actually need to touch live here. Nothing in the

other files should need editing between runs -- just this one.

"""

import os

import helper


class Config:

    def __init__(self):

        # -------------------------------
        # INPUT FILES
        # -------------------------------
        self.ra_excel_path = r"D:\LMC\Balaji Associates\ALL BILL MASTER DATA BASMT (1)-1.xlsx"
        self.pdf_path = r"D:\LMC\Balaji Associates\RA-05\Scanned\RA-05_rotated.pdf"

        # -------------------------------
        # OUTPUT ROOT
        # -------------------------------
        self.output_root = r"D:\LMC\Balaji Associates\RA-05\Separated"

        # -------------------------------
        # EXCEL COLUMNS
        # -------------------------------
        self.name_col = helper.alphabet_mapping['i']
        self.meter_col = helper.alphabet_mapping['m']
        # Column C holds a connection number that repeats for every row
        # belonging to the same connection -- this is what rows are
        # actually grouped by. (Name is still read separately, just for
        # folder naming -- two different connections can share a name.)
        self.group_col = helper.alphabet_mapping['b']

        # -------------------------------
        # ROW RANGE
        # -------------------------------
        self.start_row = 947 - 2
        self.end_row = 1635 - 2  # Change if required

        # -------------------------------
        # PDF PAGE LAYOUT
        # -------------------------------
        # The scanned PDFs come in a few different page shapes. Set this to
        # match whichever PDF you're currently processing:
        #
        #   "MIR_FIRST"  : MIR,JC, MIR,JC, ... , GI, blank
        #                  (2 pages per row: MIR + JC. Ends with GI then blank.)
        #
        #   "GI_FIRST"   : GI, blank, MIR,JC, MIR,JC, ...
        #                  (same 2-pages-per-row shape, GI+blank moved to front.)
        #
        #   "GI_JC_ONLY" : GI, JC, JC, ...
        #                  (only 1 page per row -- no separate MIR page -- and
        #                  no blank page. One GI page starts the group,
        #                  followed by one JC page per customer row.)
        self.pdf_structure = "GI_JC_ONLY"

        # -------------------------------
        # SAFETY SWITCH
        # -------------------------------
        # Leave this True the first time you run it. It prints every MIR/PNG/GI
        # page number it WOULD extract, for every customer, without writing any
        # files. Open the real PDF side by side and confirm the printed page
        # numbers actually match MIR/JC/GI/blank in the right places before you
        # set this to False and let it write real files.
        self.dry_run = True

    @property
    def dry_run_report_path(self):
        return os.path.join(self.output_root, "dry_run_page_mapping.xlsx")

    def ensure_output_root(self):
        os.makedirs(self.output_root, exist_ok=True)